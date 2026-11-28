#!/usr/bin/env python3
"""Run fast local/CI verification across Evidence Pack schemas, Conftest policies, unit tests, docs, and manifests."""
from __future__ import annotations

import argparse
import base64
import json
import re
import shutil
import subprocess
import sys
import unittest
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from referencing import Registry
from referencing.jsonschema import DRAFT202012

ROOT = Path(__file__).resolve().parent.parent


def _strict_format_checker() -> FormatChecker:
    checker = FormatChecker()

    @checker.checks("date-time", raises=ValueError)
    def _is_rfc3339(value: object) -> bool:
        if not isinstance(value, str) or "T" not in value.upper():
            return False
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00").replace("z", "+00:00"))
        return parsed.tzinfo is not None

    return checker


def check_workflows_and_encoding() -> None:
    for wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        yaml.safe_load(wf.read_text(encoding="utf-8"))
        print(f"OK yaml: {wf.relative_to(ROOT).as_posix()}")

    no_bom_paths = [
        ROOT / "assets" / "javascripts" / "mermaid-init.js",
        *(ROOT / "assets" / "stylesheets").glob("*.css"),
        *(ROOT / "policies").rglob("*.rego"),
        *(ROOT / "schemas").rglob("*.json"),
        *(ROOT / "scripts").glob("*.py"),
        *(ROOT / "tests").glob("*.py"),
    ]
    for p in no_bom_paths:
        if p.read_bytes().startswith(b"\xef\xbb\xbf"):
            raise AssertionError(f"Unexpected UTF-8 BOM in {p.relative_to(ROOT)}")

    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    c_ver = str(citation.get("version", "")).strip()
    for mk_name in ("mkdocs.yml", "mkdocs.fa.yml", "mkdocs.zh.yml"):
        mk_txt = (ROOT / mk_name).read_text(encoding="utf-8")
        m_ver_match = re.search(r"(?m)^extra:\s*\n(?:[ \t]+[^\n]*\n)*?[ \t]+version:\s*([^\s#]+)", mk_txt)
        m_ver = m_ver_match.group(1).strip("'\"") if m_ver_match else ""
        if not c_ver or c_ver != m_ver:
            raise AssertionError(f"Version drift: CITATION.cff={c_ver!r} vs {mk_name}={m_ver!r}")
    pages_txt = (ROOT / ".github" / "prepare_pages.py").read_text(encoding="utf-8")
    if f"**v{c_ver}**" not in pages_txt:
        raise AssertionError(f"Version drift: prepare_pages.py banner does not contain **v{c_ver}**")
    print(f"OK encoding & version sync ({c_ver}): no UTF-8 BOM")


def check_evidence_pack_schema() -> None:
    schema_path = ROOT / "schemas" / "evidence-pack.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    attestation_schema_path = ROOT / "schemas" / "mlsecops-attestation.v1.schema.json"
    attestation_schema = json.loads(attestation_schema_path.read_text(encoding="utf-8"))
    dsse_schema_path = ROOT / "schemas" / "dsse-envelope.v1.schema.json"
    dsse_schema = json.loads(dsse_schema_path.read_text(encoding="utf-8"))

    ep_resource = DRAFT202012.create_resource(schema)
    att_resource = DRAFT202012.create_resource(attestation_schema)
    dsse_resource = DRAFT202012.create_resource(dsse_schema)
    registry = (
        Registry()
        .with_resource(schema["$id"], ep_resource)
        .with_resource("evidence-pack.schema.json", ep_resource)
        .with_resource(attestation_schema["$id"], att_resource)
        .with_resource("mlsecops-attestation.v1.schema.json", att_resource)
        .with_resource(dsse_schema["$id"], dsse_resource)
        .with_resource("dsse-envelope.v1.schema.json", dsse_resource)
    )

    validator = Draft202012Validator(schema, registry=registry, format_checker=_strict_format_checker())
    att_validator = Draft202012Validator(attestation_schema, registry=registry, format_checker=_strict_format_checker())
    dsse_validator = Draft202012Validator(dsse_schema, registry=registry, format_checker=_strict_format_checker())

    fixtures = [
        *sorted((ROOT / "schemas" / "examples").glob("*.json")),
        *sorted((ROOT / "policies" / "testdata").glob("*.json")),
    ]
    for fp in fixtures:
        validator.validate(json.loads(fp.read_text(encoding="utf-8")))
        print(f"OK schema: {fp.relative_to(ROOT).as_posix()}")

    intoto_fixtures = sorted((ROOT / "schemas" / "examples" / "intoto").glob("*.intoto.example.json"))
    if not intoto_fixtures:
        raise AssertionError("Expected at least one in-toto attestation example under schemas/examples/intoto/")
    for fp in intoto_fixtures:
        att_validator.validate(json.loads(fp.read_text(encoding="utf-8")))
        print(f"OK attestation schema: {fp.relative_to(ROOT).as_posix()}")

    dsse_fixtures = sorted((ROOT / "schemas" / "examples" / "intoto").glob("*.dsse.example.json"))
    if not dsse_fixtures:
        raise AssertionError("Expected at least one DSSE example under schemas/examples/intoto/")
    for fp in dsse_fixtures:
        env = json.loads(fp.read_text(encoding="utf-8"))
        dsse_validator.validate(env)
        decoded_stmt = json.loads(base64.b64decode(env["payload"]).decode("utf-8"))
        att_validator.validate(decoded_stmt)
        print(f"OK DSSE envelope + decoded Statement v1: {fp.relative_to(ROOT).as_posix()}")

    w_policy = json.loads((ROOT / "policies" / "witness" / "mlsecops-witness-policy.json").read_text(encoding="utf-8"))
    for step_name, step_cfg in w_policy.get("steps", {}).items():
        for att_req in step_cfg.get("attestations", []):
            for rp in att_req.get("regopolicies", []):
                mod_txt = base64.b64decode(rp["module"]).decode("utf-8")
                if "package " not in mod_txt or "deny" not in mod_txt:
                    raise AssertionError(f"Invalid Witness Rego module {rp.get('name')} in step {step_name}")
    print("OK witness policy JSON & Base64 Rego modules: policies/witness/mlsecops-witness-policy.json")

    managed = json.loads(
        (ROOT / "schemas" / "examples" / "evidence-pack.managed-api.example.json").read_text(encoding="utf-8")
    )
    agentic = json.loads(
        (ROOT / "schemas" / "examples" / "evidence-pack.example.json").read_text(encoding="utf-8")
    )
    pretraining = json.loads(
        (ROOT / "schemas" / "examples" / "evidence-pack.pretraining.example.json").read_text(encoding="utf-8")
    )
    intoto_sample = json.loads(
        (ROOT / "schemas" / "examples" / "intoto" / "evidence-pack.intoto.example.json").read_text(encoding="utf-8")
    )
    bad_ts = json.loads(json.dumps(agentic))
    bad_ts["metadata"]["timestamp"] = "not-a-timestamp"

    bad_cal = json.loads(json.dumps(agentic))
    bad_cal["metadata"]["timestamp"] = "2026-99-99T00:00:00Z"

    negative_cases = [
        ({k: v for k, v in managed.items() if k != "managedApiConfig"}, "Managed-API without managedApiConfig"),
        ({k: v for k, v in agentic.items() if k != "modelArtifact"}, "Non-managed without modelArtifact"),
        ({k: v for k, v in agentic.items() if k != "runtimeAgentConfig"}, "Agentic-MCP without runtimeAgentConfig"),
        ({k: v for k, v in pretraining.items() if k != "trainingClusterConfig"}, "Pretraining-Distributed without trainingClusterConfig"),
        (bad_ts, "Invalid RFC-3339 metadata.timestamp"),
        (bad_cal, "Out-of-range calendar date in metadata.timestamp"),
    ]
    for payload, label in negative_cases:
        try:
            validator.validate(payload)
        except ValidationError:
            print(f"OK schema reject: {label}")
            continue
        raise AssertionError(f"Expected ValidationError for {label}")

    bad_att = json.loads(json.dumps(intoto_sample))
    bad_att["_type"] = "https://example.org/wrong-statement-type"
    try:
        att_validator.validate(bad_att)
    except ValidationError:
        print("OK attestation schema reject: Wrong in-toto _type")
    else:
        raise AssertionError("Expected ValidationError for wrong in-toto _type")

    bad_subj = json.loads(json.dumps(intoto_sample))
    bad_subj["subject"] = [{"name": "missing-digest"}]
    try:
        att_validator.validate(bad_subj)
    except ValidationError:
        print("OK attestation schema reject: ResourceDescriptor without digest")
    else:
        raise AssertionError("Expected ValidationError for ResourceDescriptor without digest")

    dsse_sample = json.loads(
        (ROOT / "schemas" / "examples" / "intoto" / "evidence-pack.dsse.example.json").read_text(encoding="utf-8")
    )
    bad_dsse = json.loads(json.dumps(dsse_sample))
    bad_dsse["payloadType"] = "application/json"
    try:
        dsse_validator.validate(bad_dsse)
    except ValidationError:
        print("OK DSSE schema reject: Wrong DSSE payloadType")
    else:
        raise AssertionError("Expected ValidationError for wrong DSSE payloadType")


def check_chapters_code_and_diagrams() -> None:
    en_chapters = sorted((ROOT / "chapters-en").glob("*.md"))
    src_dir = ROOT / "assets" / "diagrams" / "source"
    png_dir = ROOT / "assets" / "diagrams"
    fence_re = re.compile(r"```([a-zA-Z0-9_-]*)\s*\n(.*?)```", re.S)

    mmd_norms = {
        f.name: "\n".join(l.rstrip() for l in f.read_text(encoding="utf-8").strip().splitlines())
        for f in sorted(src_dir.glob("*.mmd"))
    }

    total_checked = 0
    for lang_dir in ("chapters-en", "chapters-fa", "chapters-zh"):
        chs = sorted((ROOT / lang_dir).glob("*.md"))
        if len(chs) != len(en_chapters):
            raise AssertionError(f"Chapter count mismatch in {lang_dir}: {len(chs)} vs {len(en_chapters)}")
        for ch in chs:
            txt = ch.read_text(encoding="utf-8")
            prefix = ch.stem + "_"
            cand_norms = [norm for name, norm in mmd_norms.items() if name.startswith(prefix)]
            for m in fence_re.finditer(txt):
                lang = m.group(1).lower()
                body = m.group(2)
                if lang in ("yaml", "yml"):
                    list(yaml.safe_load_all(body))
                elif lang == "json":
                    json.loads(body)
                elif lang == "mermaid":
                    norm = "\n".join(l.rstrip() for l in body.strip().splitlines())
                    if norm not in cand_norms:
                        raise AssertionError(f"Inline mermaid in {lang_dir}/{ch.name} does not match any {ch.stem}_*.mmd")

            for ref in re.finditer(r"assets/diagrams/([^)\s]+\.png)", txt):
                if not (png_dir / ref.group(1)).is_file():
                    raise AssertionError(f"Missing diagram PNG {ref.group(1)} referenced in {lang_dir}/{ch.name}")
            total_checked += 1

    for mmd_name in mmd_norms:
        png_name = mmd_name[:-4] + ".png"
        if not (png_dir / png_name).is_file():
            raise AssertionError(f"Missing PNG companion for {mmd_name}")
    print(f"OK chapters & diagrams: {total_checked} files (EN/FA/ZH), syntax/parity verified")


def check_release_manifest() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import generate_release_manifest as grm

    files = {p.relative_to(ROOT).as_posix() for p in grm.iter_files()}
    required = [
        "policies/cp8_cp9_admission.rego",
        "policies/cp8_cp9_admission_test.rego",
        "policies/k8s/inference_workload.rego",
        "policies/k8s/inference_workload_test.rego",
        "schemas/evidence-pack.schema.json",
        "schemas/mlsecops-attestation.v1.schema.json",
        "schemas/dsse-envelope.v1.schema.json",
        "schemas/examples/evidence-pack.managed-api.example.json",
        "schemas/examples/evidence-pack.pretraining.example.json",
        "schemas/examples/intoto/evidence-pack.intoto.example.json",
        "schemas/examples/intoto/evidence-pack.dsse.example.json",
        "policies/witness/mlsecops-witness-policy.json",
        "policies/witness/README.md",
        "scripts/ai_security_scan.py",
        "scripts/build-docx.py",
        "scripts/eval_benchmark.py",
        "scripts/README.md",
        "scripts/verify_repo.py",
        "references/STANDARDS-ALIGNMENT.md",
        "references/INTOTO-WITNESS-ARCHIVISTA.md",
        "references/EVALUATION-BENCHMARK.md",
        "tests/test_ai_security_scan.py",
        "assets/javascripts/mermaid-init.js",
        "assets/stylesheets/rtl-fixes.css",
        "README.fa.md",
        "README.zh.md",
        "GETTING-STARTED.fa.md",
        "GETTING-STARTED.zh.md",
        "mkdocs.fa.yml",
        "mkdocs.zh.yml",
        "chapters-fa/01-intro.md",
        "chapters-zh/01-intro.md",
        "references/fa/STANDARDS-ALIGNMENT.md",
        "references/zh/STANDARDS-ALIGNMENT.md",
        "i18n/fa/CHANGELOG.md",
        "i18n/zh/CHANGELOG.md",
    ]
    missing = [r for r in required if r not in files]
    if missing:
        raise AssertionError(f"Manifest excludes required paths: {missing}")
    print(f"OK release manifest coverage: {len(files)} files")


def run_python_unit_tests() -> None:
    tests_dir = ROOT / "tests"
    if tests_dir.is_dir():
        suite = unittest.defaultTestLoader.discover(str(tests_dir), pattern="test_*.py", top_level_dir=str(tests_dir))
        result = unittest.TextTestRunner(verbosity=1).run(suite)
        if not result.wasSuccessful():
            raise AssertionError(f"Python unit tests failed: {len(result.failures)} failures, {len(result.errors)} errors")
        print(f"OK unit tests: {result.testsRun} tests passed")

    sys.path.insert(0, str(ROOT / "scripts"))
    import ai_security_scan as scanner

    for ex in sorted((ROOT / "schemas" / "examples").glob("*.json")):
        doc = json.loads(ex.read_text(encoding="utf-8"))
        pins = scanner.extract_mcp_server_hashes(doc) or doc.get("cryptographicProvenance", {}).get("mcpSchemaHashes") or None
        hits = scanner.scan_mcp_document(doc, ex.name, pinned_hashes=pins)
        if hits:
            raise AssertionError(f"Clean example {ex.name} triggered scanner findings: {hits}")
    unpinned_doc = json.loads((ROOT / "policies" / "testdata" / "evidence-pack.fail-unpinned-mcp.json").read_text(encoding="utf-8"))
    unpinned_hits = {
        f.rule_id
        for f in scanner.scan_mcp_document(
            unpinned_doc,
            "evidence-pack.fail-unpinned-mcp.json",
            pinned_hashes=unpinned_doc["cryptographicProvenance"]["mcpSchemaHashes"],
        )
    }
    if "MCP09-UNPINNED-01" not in unpinned_hits:
        raise AssertionError(f"Expected MCP09-UNPINNED-01 on fail-unpinned-mcp fixture, got {unpinned_hits}")
    import eval_benchmark as eb

    _, bench_summary = eb.run_scanner_benchmark()
    if bench_summary["fn"] != 0 or bench_summary["fp"] != 0:
        raise AssertionError(f"Controlled benchmark regression: {bench_summary}")
    print(f"OK scanner & benchmark check: {bench_summary['total_cases']} cases, recall={bench_summary['recall']:.0%}, fpr={bench_summary['false_positive_rate']:.0%}")


def run_conftest(conftest_bin: str | None, require: bool) -> None:
    exe = conftest_bin or shutil.which("conftest")
    if not exe:
        if require:
            raise FileNotFoundError("conftest binary not found (--require-conftest set)")
        print("SKIP conftest: binary not on PATH")
        return

    def run(args: list[str], expect_fail: bool = False, expect_substr: str | None = None) -> None:
        proc = subprocess.run([exe, *args], cwd=ROOT, text=True, capture_output=True)
        combined = proc.stdout + proc.stderr
        if expect_fail:
            if proc.returncode == 0:
                raise AssertionError(f"Expected failure for conftest {' '.join(args)}:\n{combined}")
        elif proc.returncode != 0:
            raise AssertionError(f"Conftest failed ({proc.returncode}) for {' '.join(args)}:\n{combined}")
        if expect_substr and expect_substr not in combined:
            raise AssertionError(f"Expected {expect_substr!r} in conftest output:\n{combined}")

    run(["verify", "--policy", "policies"])
    print("OK conftest verify: policies/ + policies/k8s/")

    for ok_pack in sorted((ROOT / "schemas" / "examples").glob("*.json")):
        run(["test", "--policy", "policies", str(ok_pack.relative_to(ROOT))])
        print(f"OK conftest pass: {ok_pack.relative_to(ROOT).as_posix()}")

    run(
        ["test", "--policy", "policies", "policies/testdata/evidence-pack.fail-digest.json"],
        expect_fail=True,
        expect_substr="CRITICAL [CP8->CP9]",
    )
    run(
        ["test", "--policy", "policies", "policies/testdata/evidence-pack.fail-unpinned-mcp.json"],
        expect_fail=True,
        expect_substr="CRITICAL [Ch.8 MCP09]",
    )
    run(["test", "--policy", "policies/k8s", "--namespace", "mlsecops.k8s", "policies/k8s/testdata/inference-pass.yaml"])
    run(
        ["test", "--policy", "policies/k8s", "--namespace", "mlsecops.k8s", "policies/k8s/testdata/inference-fail.yaml"],
        expect_fail=True,
        expect_substr="CRITICAL [Ch.16/CP9]",
    )
    print("OK conftest fixtures: Evidence Pack + Kubernetes workload checks passed")


def run_mkdocs_strict() -> None:
    subprocess.run([sys.executable, str(ROOT / ".github" / "prepare_pages.py")], cwd=ROOT, check=True)
    subprocess.run(["mkdocs", "build", "--strict", "-f", "mkdocs.yml", "-d", "site"], cwd=ROOT, check=True)
    subprocess.run(["mkdocs", "build", "--strict", "-f", "mkdocs.fa.yml", "-d", "site/fa"], cwd=ROOT, check=True)
    subprocess.run(["mkdocs", "build", "--strict", "-f", "mkdocs.zh.yml", "-d", "site/zh"], cwd=ROOT, check=True)
    from bs4 import BeautifulSoup

    site = ROOT / "site"
    html_files = list(site.rglob("*.html"))
    ids_by_page: dict[Path, set[str]] = {}
    links_by_page: list[tuple[Path, str]] = []

    # Single DOM parse per HTML page (~2x faster than separate ID + link passes).
    for p in html_files:
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="replace"), "html.parser")
        resolved = p.resolve()
        ids_by_page[resolved] = {el["id"] for el in soup.find_all(id=True)}
        for div in soup.find_all("div", class_="mermaid"):
            nxt = div.find_next_sibling()
            if nxt and nxt.name == "p" and nxt.find("img"):
                raise AssertionError(f"Duplicate Mermaid+PNG block in {p.relative_to(site)}")
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if not href.startswith(("http://", "https://", "mailto:", "javascript:", "#__")):
                links_by_page.append((p, href))

    for p, href in links_by_page:
        target_str, frag = (href.split("#", 1) + [""])[:2]
        frag = unquote(frag)
        if not target_str:
            target = p.resolve()
        else:
            if target_str.startswith("/MLSecOps/"):
                cand = site / target_str[len("/MLSecOps/") :]
            elif target_str.startswith("/"):
                cand = site / target_str.lstrip("/")
            else:
                cand = p.parent / target_str
            if cand.is_dir():
                cand = cand / "index.html"
            elif not cand.exists() and Path(str(cand) + "/index.html").exists():
                cand = Path(str(cand) + "/index.html")
            target = cand.resolve()
            if not target.exists():
                raise AssertionError(f"Broken built link in {p.relative_to(site)}: {href}")
        if frag and frag not in ids_by_page.get(target, set()):
            raise AssertionError(f"Broken built anchor in {p.relative_to(site)}: {href}")
    print(f"OK mkdocs & HTML audit: {len(html_files)} pages (EN/FA/ZH), 0 broken links/anchors")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-mkdocs", action="store_true", help="Prepare docs/ and verify mkdocs build --strict + site/ links")
    parser.add_argument("--require-conftest", action="store_true", help="Fail if conftest is unavailable")
    parser.add_argument("--conftest-bin", help="Explicit path to conftest executable")
    args = parser.parse_args()

    check_workflows_and_encoding()
    check_evidence_pack_schema()
    check_chapters_code_and_diagrams()
    check_release_manifest()
    run_python_unit_tests()
    run_conftest(args.conftest_bin, args.require_conftest)
    if args.with_mkdocs:
        run_mkdocs_strict()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
