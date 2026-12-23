#!/usr/bin/env python3
"""Copy markdown sources into docs/, docs-fa/, and docs-zh/ for MkDocs GitHub Pages build."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_SRC = ROOT / "assets"

COPY_ROOT_FILES = [
    ("GETTING-STARTED.md", "getting-started.md"),
    ("CHANGELOG.md", "changelog.md"),
    ("CONTRIBUTING.md", "contributing.md"),
    ("SECURITY.md", "security.md"),
    ("RELEASE_NOTES.md", "release-notes.md"),
    ("GOVERNANCE.md", "governance.md"),
    ("DCO.md", "dco.md"),
    ("DESIGN.md", "design.md"),
    ("RELEASE-INTEGRITY.md", "release-integrity.md"),
    ("RELEASING.md", "releasing.md"),
    ("CODE_OF_CONDUCT.md", "code-of-conduct.md"),
]

NON_DOC_GH_LINKS = {
    "requirements-pages.txt": "https://github.com/MHaghighian/MLSecOps/blob/main/requirements-pages.txt",
    "scripts/requirements-docx.txt": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/requirements-docx.txt",
    ".github/workflows/": "https://github.com/MHaghighian/MLSecOps/tree/main/.github/workflows/",
    ".github/workflows/handbook-artifacts.yml": "https://github.com/MHaghighian/MLSecOps/blob/main/.github/workflows/handbook-artifacts.yml",
    ".github/workflows/docs-check.yml": "https://github.com/MHaghighian/MLSecOps/blob/main/.github/workflows/docs-check.yml",
    "releases/v1.3.0-RELEASE-BODY.md": "https://github.com/MHaghighian/MLSecOps/blob/main/releases/v1.3.0-RELEASE-BODY.md",
    "releases/v1.4.0-RELEASE-BODY.md": "https://github.com/MHaghighian/MLSecOps/blob/main/releases/v1.4.0-RELEASE-BODY.md",
    "releases/v2.0.0-RELEASE-BODY.md": "https://github.com/MHaghighian/MLSecOps/blob/main/releases/v2.0.0-RELEASE-BODY.md",
    "releases/v2.0.1-RELEASE-BODY.md": "https://github.com/MHaghighian/MLSecOps/blob/main/releases/v2.0.1-RELEASE-BODY.md",
    "scripts/README.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/README.md",
    "scripts/README.fa.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/README.fa.md",
    "scripts/README.zh.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/README.zh.md",
    "scripts/templates/README.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/templates/README.md",
    "scripts/templates/README.fa.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/templates/README.fa.md",
    "scripts/templates/README.zh.md": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/templates/README.zh.md",
    "scripts/ai_security_scan.py": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/ai_security_scan.py",
    "scripts/eval_benchmark.py": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/eval_benchmark.py",
    "scripts/verify_repo.py": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/verify_repo.py",
    "scripts/build-docx.py": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/build-docx.py",
    "scripts/generate_release_manifest.py": "https://github.com/MHaghighian/MLSecOps/blob/main/scripts/generate_release_manifest.py",
    "tests/test_ai_security_scan.py": "https://github.com/MHaghighian/MLSecOps/blob/main/tests/test_ai_security_scan.py",
}

COMMON_ROOT_DOC_REWRITES = {
    "README.md": "index.md",
    "GETTING-STARTED.md": "getting-started.md",
    "CHANGELOG.md": "changelog.md",
    "CONTRIBUTING.md": "contributing.md",
    "SECURITY.md": "security.md",
    "RELEASE_NOTES.md": "release-notes.md",
    "GOVERNANCE.md": "governance.md",
    "DCO.md": "dco.md",
    "DESIGN.md": "design.md",
    "RELEASE-INTEGRITY.md": "release-integrity.md",
    "RELEASING.md": "releasing.md",
    "CODE_OF_CONDUCT.md": "code-of-conduct.md",
}

REF_NAME_MAP = {
    "AARM-ALIGNMENT.md": "aarm-alignment.md",
    "STANDARDS-ALIGNMENT.md": "standards-alignment.md",
    "EVALUATION-BENCHMARK.md": "evaluation-benchmark.md",
    "INTOTO-WITNESS-ARCHIVISTA.md": "intoto-witness-archivista.md",
}


def _normalize_mkdocs_fragment(match: re.Match[str]) -> str:
    label, target, frag = match.group(1), match.group(2), match.group(3)
    if target.startswith(("http://", "https://", "mailto:")):
        return match.group(0)
    frag = re.sub(r"-{2,}", "-", frag)
    return f"[{label}]({target}#{frag})"


def _common_rewrite(text: str, *, rewrite_readme: bool = True, lang: str = "en") -> str:
    for rel, gh_url in NON_DOC_GH_LINKS.items():
        for prefix in ("", "../", "../../"):
            text = text.replace(f"]({prefix}{rel})", f"]({gh_url})")
            text = text.replace(f"]({prefix}{rel}#", f"]({gh_url}#")

    # Cross-language root entrypoints ONLY when rewrite_readme=True (avoid clobbering schemas/README.md or policies/README.md)
    if rewrite_readme:
        if lang == "en":
            text = text.replace("](README.fa.md)", "](/MLSecOps/fa/)").replace("](README.zh.md)", "](/MLSecOps/zh/)")
            text = text.replace("](GETTING-STARTED.fa.md)", "](/MLSecOps/fa/getting-started/)").replace("](GETTING-STARTED.zh.md)", "](/MLSecOps/zh/getting-started/)")
        elif lang == "fa":
            text = text.replace("](README.md)", "](/MLSecOps/)").replace("](README.zh.md)", "](/MLSecOps/zh/)")
            text = text.replace("](GETTING-STARTED.md)", "](/MLSecOps/getting-started/)").replace("](GETTING-STARTED.zh.md)", "](/MLSecOps/zh/getting-started/)")
        elif lang == "zh":
            text = text.replace("](README.md)", "](/MLSecOps/)").replace("](README.fa.md)", "](/MLSecOps/fa/)")
            text = text.replace("](GETTING-STARTED.md)", "](/MLSecOps/getting-started/)").replace("](GETTING-STARTED.fa.md)", "](/MLSecOps/fa/getting-started/)")

    for old, new in COMMON_ROOT_DOC_REWRITES.items():
        if not rewrite_readme and old == "README.md":
            continue
        text = text.replace(f"]({old})", f"]({new})").replace(f"]({old}#", f"]({new}#")
        text = text.replace(f"](../{old})", f"](../{new})").replace(f"](../{old}#", f"](../{new}#")

    for src_ref, low_ref in REF_NAME_MAP.items():
        for pfx in ("", "../", "../../", "references/", "../references/", "../../references/"):
            target = (pfx + low_ref) if "references/" in pfx or pfx in ("", "../", "../../") else low_ref
            text = text.replace(f"]({pfx}{src_ref})", f"]({target})").replace(f"]({pfx}{src_ref}#", f"]({target}#")

    text = re.sub(r"\[([^\]]+)\]\(([^)#\s]*)#([^)\s]+)\)", _normalize_mkdocs_fragment, text)
    text = text.replace("{#reading-paths}", "")
    text = re.sub(
        r"(```mermaid\s*\n.*?\n```)\s*\n+!\[\]\(\.\./assets/diagrams/[^)]+\)\n?",
        r"\1\n\n",
        text,
        flags=re.DOTALL,
    )
    return text


def _rewrite_for_lang(text: str, *, lang: str, bucket: str, rewrite_readme: bool = True) -> str:
    """Adjust repo-relative localized links for docs-{lang}/ virtual tree before common rewrites."""
    if lang != "en":
        text = text.replace(f"](GETTING-STARTED.{lang}.md", "](getting-started.md")
        text = text.replace(f"](../GETTING-STARTED.{lang}.md", "](../getting-started.md")
        text = text.replace(f"](../..//GETTING-STARTED.{lang}.md", "](../getting-started.md")
        if rewrite_readme:
            text = text.replace(f"](README.{lang}.md", "](index.md")
        for orig, low in COPY_ROOT_FILES:
            for pfx in (f"i18n/{lang}/", f"../i18n/{lang}/", f"../../i18n/{lang}/"):
                rep = "../" if bucket in ("chapters", "references", "schemas", "policies") else ""
                text = text.replace(f"]({pfx}{orig}", f"]({rep}{low}")

        if bucket == "root":
            for orig, low in COPY_ROOT_FILES:
                text = text.replace(f"]({orig}", f"]({low}")
                text = text.replace(f"](../../{orig}", f"]({low}")
            text = text.replace("](../../README.md)", "](/MLSecOps/)")
            text = text.replace("](../../releases-README.md)", "](https://github.com/MHaghighian/MLSecOps/blob/main/releases/README.md)")
            text = text.replace("](releases-README.md)", "](https://github.com/MHaghighian/MLSecOps/blob/main/releases/README.md)")
            text = text.replace("](../../releases/", "](https://github.com/MHaghighian/MLSecOps/blob/main/releases/")
            text = text.replace("](releases/", "](https://github.com/MHaghighian/MLSecOps/blob/main/releases/")
            text = text.replace("](v2.0.0-RELEASE-BODY.md)", "](https://github.com/MHaghighian/MLSecOps/blob/main/releases/v2.0.0-RELEASE-BODY.md)")
            text = text.replace(f"](../../chapters-{lang}/", f"](chapters-{lang}/")
            text = text.replace(f"](../../references/{lang}/", "](references/")
            text = text.replace(f"](../../schemas/{lang}/", "](schemas/")
            text = text.replace(f"](../../policies/{lang}/", "](policies/")
            text = text.replace("](../../scripts/", "](https://github.com/MHaghighian/MLSecOps/blob/main/scripts/")
            text = text.replace("](../../assets/", "](assets/")
            text = text.replace("](schemas/)", "](schemas/README.md)")
            text = text.replace("](policies/)", "](policies/README.md)")
            text = text.replace("](../../LICENSE)", "](LICENSE)")
            text = text.replace("](../../CITATION.cff)", "](CITATION.cff)")
            text = text.replace("](../../", "](https://github.com/MHaghighian/MLSecOps/blob/main/")

        # Normalize localized references/<lang>/ & schemas/<lang>/ & policies/<lang>/ paths globally first
        text = text.replace(f"references/{lang}/", "references/")
        text = text.replace(f"schemas/{lang}/", "schemas/")
        text = text.replace(f"policies/{lang}/k8s-README.md", "policies/k8s/README.md")
        text = text.replace(f"policies/{lang}/witness-README.md", "policies/witness/README.md")
        text = text.replace(f"policies/{lang}/", "policies/")
        text = text.replace("policies/k8s-README.md", "policies/k8s/README.md")
        text = text.replace("policies/witness-README.md", "policies/witness/README.md")

        # Adjust ../../ -> ../ for files promoted 1 directory up into docs-{lang}/{references,schemas,policies}/
        if bucket in ("references", "schemas", "policies"):
            text = text.replace(f"](../../chapters-{lang}/", f"](../chapters-{lang}/")
            text = text.replace("](../../references/", "](../references/")
            text = text.replace("](../../schemas/", "](../schemas/")
            text = text.replace("](../../policies/", "](../policies/")
            text = text.replace("](../../assets/", "](../assets/")

        if bucket == "schemas":
            text = text.replace("](../examples/", "](examples/")
            for sc in ("evidence-pack.schema.json", "mlsecops-attestation.v1.schema.json", "dsse-envelope.v1.schema.json"):
                text = text.replace(f"](../{sc})", f"]({sc})")

        if bucket == "policies":
            text = text.replace("](k8s-README.md)", "](k8s/README.md)").replace("](./k8s-README.md)", "](k8s/README.md)")
            text = text.replace("](witness-README.md)", "](witness/README.md)").replace("](./witness-README.md)", "](witness/README.md)")
            for pf in ("cp8_cp9_admission.rego", "cp8_cp9_admission_test.rego"):
                text = text.replace(f"](../{pf})", f"]({pf})")
            text = text.replace("](../testdata/", "](testdata/")
        elif bucket == "policies_k8s":
            text = text.replace("](README.md)", "](../README.md)")
            text = text.replace("](cp8_cp9_admission.md)", "](../cp8_cp9_admission.md)")
            for kf in ("inference_workload.rego", "inference_workload_test.rego", "testdata/"):
                text = text.replace(f"](../k8s/{kf}", f"]({kf}")
        elif bucket == "policies_witness":
            text = text.replace("](README.md)", "](../README.md)")
            text = text.replace("](../witness/mlsecops-witness-policy.json)", "](mlsecops-witness-policy.json)")

    return _common_rewrite(text, rewrite_readme=rewrite_readme, lang=lang)


def write_doc(src: Path, dst: Path, *, lang: str = "en", bucket: str = "general", rewrite_readme: bool = True) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    raw = src.read_text(encoding="utf-8")
    dst.write_text(_rewrite_for_lang(raw, lang=lang, bucket=bucket, rewrite_readme=rewrite_readme), encoding="utf-8")


def _copy_shared_assets(docs_dir: Path) -> None:
    if ASSETS_SRC.exists():
        shutil.copytree(ASSETS_SRC, docs_dir / "assets", dirs_exist_ok=True)
        for extra_rm in (docs_dir / "assets" / "diagrams").glob("README*.md"):
            extra_rm.unlink()
    for sample_dir in ("schemas", "policies"):
        src_dir = ROOT / sample_dir
        if src_dir.exists():
            shutil.copytree(src_dir, docs_dir / sample_dir, dirs_exist_ok=True)
            for sub in ("fa", "zh"):
                sub_dir = docs_dir / sample_dir / sub
                if sub_dir.exists():
                    shutil.rmtree(sub_dir)
    for meta_file in ("LICENSE", "CITATION.cff"):
        p = ROOT / meta_file
        if p.exists():
            shutil.copy2(p, docs_dir / meta_file)
    seo_dir = ROOT / ".github" / "seo"
    if seo_dir.exists():
        for vf in seo_dir.glob("google*.html"):
            shutil.copy2(vf, docs_dir / vf.name)


def build_english_docs() -> None:
    docs = ROOT / "docs"
    if docs.exists():
        shutil.rmtree(docs)
    docs.mkdir(parents=True)

    (docs / "index.md").write_text(
        """# MLSecOps Reference Model & Practical Guide

**Languages:** **English (Default)** · [فارسی (Persian)](/MLSecOps/fa/) · [中文 (简体)](/MLSecOps/zh/)

**Open-source MLSecOps reference model and practical guide for AI security, LLM/RAG, agentic AI, and secure MLOps.**

**v2.0.1** — lifecycle control model (`CP 1–10`), machine-readable Evidence Pack schema + `in-toto` v1 / DSSE envelopes, OPA/Conftest Policy-as-Code + Witness/Archivista suites, zero-dependency static MCP/model scanner (`scripts/ai_security_scan.py`), controlled evaluation benchmark, `MLS-*` conformance profile, ISO/IEC 27090:2026 baseline, and Secure-by-Design blueprints across data, pretraining (`E.1.8`), deployment, runtime, SOC, and governance.

**Authors:** [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001)

[GitHub repository](https://github.com/MHaghighian/MLSecOps) · [mhsec.me](https://mhsec.me) · [Getting Started](getting-started.md) · [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) · [OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668)

## Topics

| Area | Start here |
|------|------------|
| MLSecOps lifecycle | [Chapter 6 — Lifecycle control model](chapters-en/06-pipeline.md) |
| LLM & RAG security | [Chapter 7](chapters-en/07-llm-rag-security.md) |
| Agentic AI & MCP | [Chapter 8](chapters-en/08-agentic-ai-security.md) |
| AI supply chain | [Chapter 5](chapters-en/05-model-artifact-supply-chain.md) |
| Implementation rollout | [Appendix E](chapters-en/17-appendix-e-implementation-reference.md) |

## Start reading

| | |
|---|---|
| [Chapter 1 — Introduction](chapters-en/01-intro.md) | Scope, principles, lifecycle overview |
| [Chapter 6 — Lifecycle control model](chapters-en/06-pipeline.md) | Ten control points and release decisions |
| [Appendix E — Implementation Reference](chapters-en/17-appendix-e-implementation-reference.md) | Architecture cards, templates, playbooks |
| [Full table of contents](chapters-en/TABLE-OF-CONTENTS.md) | All sections |

## What this guide adds

This reference model defines an independent operational control architecture cross-mapped to ISO/IEC 27090:2026, OWASP, MITRE ATLAS, NIST, ISO/IEC 42001, OpenSSF, and CSA:

1. Ten lifecycle **control points** (`CP 1–10`) with **CP 8** release approval bound to **CP 9** admission
2. Explicit separation of **release decisions** (`CP 4, 7, 8`) from **integrity verification** (`CP 9`) and evidence steps
3. Machine-readable **`Evidence Pack`** ([`schemas/`](schemas/README.md)), **`in-toto` v1 / DSSE**, and OPA/Conftest/Witness samples ([`policies/`](policies/README.md))
4. **Secure-by-Design** blueprints ([Appendix E.7](chapters-en/17-appendix-e-implementation-reference.md#e7-secure-by-design-worked-examples)) & distributed pretraining (`E.1.8`)

![MLSecOps Reference Model & Practical Guide v2.0.0 — Technical Comparison](assets/diagrams/standards-comparison-en.png)

Details in [Chapter 1](chapters-en/01-intro.md#what-this-guide-adds-beyond-isoiec-27090-owasp-openssf-and-nist).
""",
        encoding="utf-8",
    )

    _copy_shared_assets(docs)
    for src in (ROOT / "chapters-en").glob("*.md"):
        write_doc(src, docs / "chapters-en" / src.name, lang="en", bucket="chapters")
    for src_rel, dst_name in COPY_ROOT_FILES:
        src = ROOT / src_rel
        if src.exists():
            write_doc(src, docs / dst_name, lang="en", bucket="root")
    for src in (ROOT / "references").glob("*.md"):
        write_doc(src, docs / "references" / src.name.lower(), lang="en", bucket="references")
    for sample_dir in ("schemas", "policies"):
        src_dir = ROOT / sample_dir
        for md_src in src_dir.rglob("*.md"):
            if "/fa/" in md_src.as_posix() or "/zh/" in md_src.as_posix():
                continue
            write_doc(md_src, docs / sample_dir / md_src.relative_to(src_dir), lang="en", bucket=sample_dir, rewrite_readme=False)
    print(f"Prepared {docs} ({len(list((docs / 'chapters-en').glob('*.md')))} EN chapters)")


def build_localized_docs(lang: str) -> None:
    docs = ROOT / f"docs-{lang}"
    if docs.exists():
        shutil.rmtree(docs)
    docs.mkdir(parents=True)

    _copy_shared_assets(docs)

    write_doc(ROOT / f"README.{lang}.md", docs / "index.md", lang=lang, bucket="root")
    write_doc(ROOT / f"GETTING-STARTED.{lang}.md", docs / "getting-started.md", lang=lang, bucket="root")

    ch_src = ROOT / f"chapters-{lang}"
    for src in ch_src.glob("*.md"):
        write_doc(src, docs / f"chapters-{lang}" / src.name, lang=lang, bucket="chapters")

    for src_rel, dst_name in COPY_ROOT_FILES:
        src = ROOT / "i18n" / lang / src_rel
        if src.exists():
            write_doc(src, docs / dst_name, lang=lang, bucket="root")

    for src in (ROOT / "references" / lang).glob("*.md"):
        write_doc(src, docs / "references" / src.name.lower(), lang=lang, bucket="references")

    for src in (ROOT / "schemas" / lang).glob("*.md"):
        write_doc(src, docs / "schemas" / src.name, lang=lang, bucket="schemas", rewrite_readme=False)

    pol_map = [
        ("README.md", "README.md", "policies"),
        ("cp8_cp9_admission.md", "cp8_cp9_admission.md", "policies"),
        ("k8s-README.md", "k8s/README.md", "policies_k8s"),
        ("witness-README.md", "witness/README.md", "policies_witness"),
    ]
    for s_name, d_rel, bkt in pol_map:
        p = ROOT / "policies" / lang / s_name
        if p.exists():
            write_doc(p, docs / "policies" / d_rel, lang=lang, bucket=bkt, rewrite_readme=False)

    print(f"Prepared {docs} ({len(list((docs / f'chapters-{lang}').glob('*.md')))} {lang.upper()} chapters)")


def main() -> None:
    build_english_docs()
    build_localized_docs("fa")
    build_localized_docs("zh")


if __name__ == "__main__":
    main()
