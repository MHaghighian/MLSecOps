#!/usr/bin/env python3
"""Build MLSecOps Reference Model & Practical Guide DOCX and PDF editions for EN, FA, and ZH.

Uses the Word style template (reference DOCX) via Pandoc for DOCX output, embeds
diagram PNGs, and optionally exports A4 print-ready PDFs via Playwright Chromium/Edge.

Example (from repository root):

  pip install -r scripts/requirements-docx.txt
  python scripts/build-docx.py --render-mermaid --lang all --pdf
"""
from __future__ import annotations

import argparse
import hashlib
import html
import os
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

try:
    import pypandoc
    from docx import Document
except ImportError:
    print("Install dependencies: pip install -r scripts/requirements-docx.txt", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = Path(__file__).resolve().parent
DIAGRAMS = ROOT / "assets" / "diagrams"
DIAGRAM_SOURCE = DIAGRAMS / "source"
CITATION = ROOT / "CITATION.cff"
DIST = ROOT / "dist"
TEMPLATE_DIR = SCRIPTS / "templates"
DEFAULT_TEMPLATE = TEMPLATE_DIR / "reference.docx"
TEMPLATE_URL = (
    "https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/"
    "MLSecOps-Practical-Reference-Guide-v1.0.0.docx"
)
TEMPLATE_SHA256 = "5e187f4b7b941b2947eed1232c52df17ef9b0279670fabb6a76ef8697c2dc407"
IMAGE_WIDTH = "6.3in"

CHAPTER_FILES = [
    "01-intro.md",
    "02-scope-risk-threat-model.md",
    "03-threat-landscape.md",
    "04-data-security-privacy.md",
    "05-model-artifact-supply-chain.md",
    "06-pipeline.md",
    "07-llm-rag-security.md",
    "08-agentic-ai-security.md",
    "09-anti-patterns.md",
    "10-monitoring-soc-ir.md",
    "11-governance-evidence.md",
    "12-threat-control-tools-map.md",
    "13-case-studies.md",
    "14-maturity-roadmap.md",
    "15-conclusion-appendix.md",
    "16-kubernetes-deployment-reference.md",
    "17-appendix-e-implementation-reference.md",
]

LANG_SPECS = {
    "en": {
        "chapters_dir": "chapters-en",
        "dir": "ltr",
        "html_lang": "en",
        "font": '"Segoe UI", "Inter", system-ui, -apple-system, sans-serif',
        "google_font": None,
        "title": "MLSecOps Reference Model & Practical Guide v{version}",
        "subtitle": (
            "Independent open-source reference model and practical guide — securing AI systems "
            "across the lifecycle. Built from chapters-en/ (v{version})."
        ),
        "authors": "Authors: Moslem Haghighian & Arian Gharedaghi · CC BY-SA 4.0 · DOI: 10.5281/zenodo.21206780",
        "out_suffix": "",
        "validate_terms": [
            "References / Source mapping",
            "lifecycle control model",
            "Appendix E",
            "Chapter 16",
            "v{version}",
        ],
    },
    "fa": {
        "chapters_dir": "chapters-fa",
        "dir": "rtl",
        "html_lang": "fa",
        "font": '"Vazirmatn", "Segoe UI", Tahoma, sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;700&display=swap",
        "title": "مدل مرجع و راهنمای عملی MLSecOps — نسخه v{version}",
        "subtitle": (
            "مدل مرجع و راهنمای عملی متن‌باز برای ایمن‌سازی سیستم‌های هوش مصنوعی در سراسر چرخه حیات "
            "(برگرفته از chapters-fa/ — نسخه v{version})."
        ),
        "authors": "نویسندگان: مسلم حقیقیان و آرین قره‌داغی · CC BY-SA 4.0 · DOI: 10.5281/zenodo.21206780",
        "out_suffix": "-fa",
        "validate_terms": [
            "مراجع",
            "چرخه",
            "پیوست",
            "فصل",
            "v{version}",
        ],
    },
    "zh": {
        "chapters_dir": "chapters-zh",
        "dir": "ltr",
        "html_lang": "zh-CN",
        "font": '"Microsoft YaHei", "Noto Sans SC", "PingFang SC", "Segoe UI", sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;600;700&display=swap",
        "title": "MLSecOps 参考模型与实践指南 v{version}",
        "subtitle": (
            "独立的开源参考模型与工程实践指南 —— 覆盖 AI 全生命周期安全治理、控制门禁与证据包"
            "（基于 chapters-zh/ 构建 · v{version}）。"
        ),
        "authors": "作者：Moslem Haghighian & Arian Gharedaghi · CC BY-SA 4.0 · DOI: 10.5281/zenodo.21206780",
        "out_suffix": "-zh",
        "validate_terms": [
            "参考",
            "控制点",
            "附录",
            "第 16 章",
            "v{version}",
        ],
    },
}

PNG_REF = re.compile(r"!\[[^\]]*\]\(\.\./assets/diagrams/([^)]+)\)")
MERMAID_BLOCK = re.compile(r"```mermaid\s*\n(.*?)\n```", re.DOTALL)


def read_version() -> str:
    if not CITATION.exists():
        raise FileNotFoundError(f"Missing {CITATION}")
    for line in CITATION.read_text(encoding="utf-8").splitlines():
        if line.startswith("version:"):
            return line.split(":", 1)[1].strip().strip('"')
    raise RuntimeError("version not found in CITATION.cff")


def output_name(version: str, lang: str = "en", ext: str = "docx") -> str:
    suffix = LANG_SPECS[lang]["out_suffix"]
    return f"MLSecOps-Reference-Model-v{version}{suffix}.{ext}"


def legacy_template_candidates() -> list[Path]:
    return [
        ROOT / "MLSecOps-Guide-v0.1.pre-v0.1.2-backup.docx",
        ROOT / "MLSecOps-Practical-Reference-Guide-v1.0.0.docx",
        ROOT / "MLSecOps-Guide-v0.1.docx",
    ]


def download_template(dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading reference template -> {dest}")
    urllib.request.urlretrieve(TEMPLATE_URL, dest)
    if not dest.exists() or dest.stat().st_size < 100_000:
        raise RuntimeError(f"Template download failed or file too small: {dest}")
    actual = hashlib.sha256(dest.read_bytes()).hexdigest().lower()
    if actual != TEMPLATE_SHA256:
        dest.unlink(missing_ok=True)
        raise RuntimeError(f"Template SHA-256 mismatch: expected {TEMPLATE_SHA256}, got {actual}")
    return dest


def resolve_reference(explicit: Path | None) -> Path:
    if explicit:
        if not explicit.exists():
            raise FileNotFoundError(f"Reference DOCX not found: {explicit}")
        return explicit.resolve()

    env = os.environ.get("MLSECOPS_REFERENCE_DOCX")
    if env:
        path = Path(env)
        if path.exists():
            return path.resolve()

    if DEFAULT_TEMPLATE.exists():
        return DEFAULT_TEMPLATE.resolve()

    for candidate in legacy_template_candidates():
        if candidate.exists():
            print(f"Using legacy reference template: {candidate.name}")
            return candidate.resolve()

    return download_template(DEFAULT_TEMPLATE)


def collect_required_pngs(chapters_dir: Path) -> set[str]:
    names: set[str] = set()
    for chapter in CHAPTER_FILES:
        p = chapters_dir / chapter
        if p.exists():
            names.update(PNG_REF.findall(p.read_text(encoding="utf-8")))
    return names


def ensure_diagram_pngs(chapters_dir: Path, render_mermaid: bool) -> None:
    required = collect_required_pngs(chapters_dir)
    missing = [name for name in sorted(required) if not (DIAGRAMS / name).exists()]
    if not missing:
        print(f"Diagram PNGs OK ({len(required)} referenced)")
        return
    if not render_mermaid:
        raise FileNotFoundError(
            "Missing diagram PNGs in assets/diagrams/: "
            + ", ".join(missing[:5])
            + (" ..." if len(missing) > 5 else "")
            + ". Re-run with --render-mermaid or export PNGs from assets/diagrams/source/*.mmd"
        )

    if str(SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SCRIPTS))
    from mermaid_to_png import mermaid_renderer_session, render_mermaid_to_png

    print(f"Rendering {len(missing)} missing diagram PNG(s) ...")
    with mermaid_renderer_session():
        for name in missing:
            src = DIAGRAM_SOURCE / name.replace(".png", ".mmd")
            if not src.exists():
                raise FileNotFoundError(f"No Mermaid source for {name}: expected {src}")
            out = DIAGRAMS / name
            render_mermaid_to_png(src.read_text(encoding="utf-8"), out)
            print(f"  {name}")


def md_for_export(path: Path, assets_dir: Path, *, use_file_uri: bool = False) -> str:
    """Normalize chapter markdown for DOCX/PDF export with resolved image paths."""
    if str(SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SCRIPTS))

    text = path.read_text(encoding="utf-8")

    # Prefer the checked-in PNG fallback when a mermaid fence already pairs with one underneath.
    text = re.sub(
        r"```mermaid\s*\n.*?\n```\s*\n+(?=!\[\]\(\.\./assets/diagrams/[^)]+\))",
        "",
        text,
        flags=re.DOTALL,
    )

    if MERMAID_BLOCK.search(text):
        from mermaid_to_png import replace_mermaid_with_images

        text = replace_mermaid_with_images(text, assets_dir, path.stem)

    def png_repl(match: re.Match[str]) -> str:
        filename = match.group(1)
        png = (DIAGRAMS / filename).resolve()
        if not png.exists():
            raise FileNotFoundError(f"Diagram PNG not found: {png}")
        if use_file_uri:
            return f"\n\n![]({png.as_uri()})\n\n"
        return f"\n\n![]({png.as_posix()}){{width={IMAGE_WIDTH}}}\n\n"

    text = PNG_REF.sub(png_repl, text)
    text = re.sub(r"(?<!!)\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\s*\{#[^}]+\}", "", text)
    return text


def build_full_markdown(lang: str, version: str, assets_dir: Path) -> str:
    spec = LANG_SPECS[lang]
    chapters_dir = ROOT / spec["chapters_dir"]
    title = spec["title"].format(version=version)
    subtitle = spec["subtitle"].format(version=version)

    parts: list[str] = []
    if spec["dir"] == "rtl":
        parts.extend(["---", f'lang: {spec["html_lang"]}', "dir: rtl", "---", ""])
    parts.extend(
        [
            f"# {title}",
            "",
            subtitle,
            "",
            spec["authors"],
            "",
            "\\newpage",
            "",
        ]
    )
    for name in CHAPTER_FILES:
        parts.append(md_for_export(chapters_dir / name, assets_dir, use_file_uri=False))
        parts.append("")
        parts.append("\\newpage")
        parts.append("")
    return "\n".join(parts)


def pandoc_build(md_text: str, reference: Path, assets_dir: Path, chapters_dir: Path, output: Path) -> None:
    tmp_dir = Path(tempfile.mkdtemp())
    try:
        md_file = tmp_dir / "MLSecOps-Guide.md"
        md_file.write_text(md_text, encoding="utf-8")
        resource_paths = [
            assets_dir.as_posix(),
            DIAGRAMS.as_posix(),
            ROOT.as_posix(),
            chapters_dir.as_posix(),
        ]
        pypandoc.convert_file(
            str(md_file),
            "docx",
            format="md",
            outputfile=str(output),
            extra_args=[
                f"--reference-doc={reference}",
                f"--resource-path={os.pathsep.join(resource_paths)}",
            ],
        )
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def build_pdf(lang: str, version: str, assets_dir: Path, pdf_output: Path) -> None:
    """Render all localized chapters into an A4 PDF via Playwright Chromium."""
    import markdown
    from playwright.sync_api import sync_playwright

    spec = LANG_SPECS[lang]
    chapters_dir = ROOT / spec["chapters_dir"]
    title = spec["title"].format(version=version)
    subtitle = spec["subtitle"].format(version=version)
    font_link = f'<link rel="stylesheet" href="{spec["google_font"]}" />' if spec.get("google_font") else ""

    chapter_sections: list[str] = []
    for name in CHAPTER_FILES:
        ch_md = md_for_export(chapters_dir / name, assets_dir, use_file_uri=True)
        ch_html = markdown.markdown(ch_md, extensions=["tables", "fenced_code", "sane_lists"])
        chapter_sections.append(f'<section class="chapter">{ch_html}</section>')

    full_html = f"""<!doctype html>
<html lang="{spec['html_lang']}" dir="{spec['dir']}">
<head>
<meta charset="utf-8" />
<title>{html.escape(title)}</title>
{font_link}
<style>
  @page {{ size: A4; margin: 18mm 15mm 18mm 15mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: {spec['font']};
    font-size: 10.5pt;
    line-height: 1.58;
    color: #1e293b;
    margin: 0;
  }}
  .cover {{
    border: 1.5px solid #cbd5e1;
    border-top: 6px solid #1d4ed8;
    border-radius: 8px;
    padding: 28px 26px;
    background: #f8fafc;
    page-break-after: always;
  }}
  .cover h1 {{ font-size: 22pt; color: #0f172a; margin: 0 0 10px 0; border: none; padding: 0; }}
  .cover p {{ font-size: 11pt; color: #334155; margin: 8px 0; }}
  .cover .meta {{ margin-top: 18px; font-size: 9.5pt; color: #475569; border-top: 1px solid #e2e8f0; padding-top: 10px; }}
  section.chapter {{ page-break-before: always; }}
  section.chapter:first-of-type {{ page-break-before: avoid; }}
  h1 {{ font-size: 17pt; color: #0f172a; border-bottom: 2px solid #1d4ed8; padding-bottom: 4px; margin-top: 0; }}
  h2 {{ font-size: 13pt; color: #1e3a8a; margin-top: 16px; page-break-after: avoid; }}
  h3 {{ font-size: 11pt; color: #0f172a; margin-top: 12px; page-break-after: avoid; }}
  table {{ width: 100%; border-collapse: collapse; margin: 10px 0; font-size: 8.8pt; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 5px 7px; vertical-align: top; word-break: break-word; text-align: {"right" if spec['dir'] == "rtl" else "left"}; }}
  th {{ background: #eff6ff; color: #0f172a; font-weight: 700; }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  pre {{
    direction: ltr;
    text-align: left;
    background: #0f172a;
    color: #e2e8f0;
    padding: 9px 11px;
    border-radius: 5px;
    font-size: 8.2pt;
    overflow-wrap: anywhere;
    white-space: pre-wrap;
    page-break-inside: avoid;
  }}
  code {{
    direction: ltr;
    unicode-bidi: embed;
    font-family: "Roboto Mono", "Cascadia Mono", Consolas, monospace;
    font-size: 8.8pt;
    background: #f1f5f9;
    padding: 1px 3px;
    border-radius: 3px;
  }}
  pre code {{ background: transparent; padding: 0; color: inherit; }}
  blockquote {{
    border-{"right" if spec['dir'] == "rtl" else "left"}: 4px solid #3b82f6;
    background: #eff6ff;
    margin: 8px 0;
    padding: 6px 12px;
    color: #1e293b;
  }}
  img {{ max-width: 100%; height: auto; display: block; margin: 10px auto; page-break-inside: avoid; }}
</style>
</head>
<body>
  <div class="cover">
    <h1>{html.escape(title)}</h1>
    <p>{html.escape(subtitle)}</p>
    <p class="meta">{html.escape(spec['authors'])}</p>
  </div>
  {"".join(chapter_sections)}
</body>
</html>"""

    tmp_dir = Path(tempfile.mkdtemp())
    try:
        html_file = tmp_dir / f"guide-{lang}.html"
        html_file.write_text(full_html, encoding="utf-8")
        with sync_playwright() as p:
            browser = None
            for ch in ("msedge", "chrome"):
                try:
                    browser = p.chromium.launch(channel=ch)
                    break
                except Exception:
                    continue
            if browser is None:
                browser = p.chromium.launch()
            try:
                page = browser.new_page()
                page.goto(html_file.as_uri(), wait_until="networkidle")
                page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
                page.pdf(
                    path=str(pdf_output),
                    format="A4",
                    print_background=True,
                    display_header_footer=True,
                    header_template='<div style="font-size:8px;color:#64748b;width:100%;text-align:center;"></div>',
                    footer_template=(
                        '<div style="font-size:8px;color:#64748b;width:100%;text-align:center;">'
                        '<span class="pageNumber"></span> / <span class="totalPages"></span>'
                        "</div>"
                    ),
                    margin={"top": "18mm", "right": "15mm", "bottom": "18mm", "left": "15mm"},
                )
                page.close()
            finally:
                browser.close()
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
    print(f"Saved PDF {pdf_output} ({pdf_output.stat().st_size // 1024} KB)")


def count_embedded_media(docx_path: Path) -> int:
    with zipfile.ZipFile(docx_path) as zf:
        return sum(
            1
            for name in zf.namelist()
            if name.startswith("word/media/") and name.lower().endswith(".png")
        )


def validate_docx(docx_path: Path, lang: str, version: str, min_pngs: int) -> None:
    doc = Document(str(docx_path))
    full = "\n".join(p.text for p in doc.paragraphs)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                full += "\n" + cell.text

    media_pngs = count_embedded_media(docx_path)
    print(f"Embedded PNG media files ({lang}): {media_pngs}")
    if media_pngs < min_pngs:
        raise RuntimeError(f"Expected >= {min_pngs} embedded diagram PNGs, found {media_pngs}")

    must_present = [t.format(version=version) for t in LANG_SPECS[lang]["validate_terms"]]
    print(f"Validation ({lang}):")
    for term in must_present:
        ok = term in full
        print(f"  present {term!r}: {'OK' if ok else 'MISSING'}")
        if not ok:
            raise RuntimeError(f"Missing expected content ({lang}): {term}")


def build_language(lang: str, version: str, reference: Path, assets_dir: Path, args: argparse.Namespace) -> None:
    spec = LANG_SPECS[lang]
    chapters_dir = ROOT / spec["chapters_dir"]
    if not chapters_dir.exists():
        raise FileNotFoundError(f"Missing chapters dir: {chapters_dir}")

    output = args.output or (DIST / output_name(version, lang, "docx"))
    output.parent.mkdir(parents=True, exist_ok=True)

    ensure_diagram_pngs(chapters_dir, render_mermaid=args.render_mermaid)

    print(f"Building markdown [{lang}] (v{version}) ...")
    if args.render_mermaid and MERMAID_BLOCK.search(
        "\n".join((chapters_dir / n).read_text(encoding="utf-8") for n in CHAPTER_FILES)
    ):
        from mermaid_to_png import mermaid_renderer_session

        with mermaid_renderer_session():
            md_text = build_full_markdown(lang, version, assets_dir)
    else:
        md_text = build_full_markdown(lang, version, assets_dir)

    print(f"Image references in markdown [{lang}]: {md_text.count('![')}")

    tmp_out = output.with_suffix(".building.docx")
    print(f"Pandoc [{lang}] -> {tmp_out.name} (reference: {reference.name}) ...")
    pandoc_build(md_text, reference, assets_dir, chapters_dir, tmp_out)

    if not args.skip_validate:
        validate_docx(tmp_out, lang, version, args.min_pngs)

    shutil.copy2(tmp_out, output)
    tmp_out.unlink(missing_ok=True)

    doc = Document(str(output))
    print(f"Saved {output} ({len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables)")

    if args.pdf:
        pdf_out = output.with_suffix(".pdf")
        build_pdf(lang, version, assets_dir, pdf_out)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", help="Guide version (default: CITATION.cff)")
    parser.add_argument(
        "--lang",
        choices=("en", "fa", "zh", "all"),
        default="all",
        help="Language edition(s) to compile (default: all -> EN, FA, ZH)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Output DOCX path (single-language mode only)",
    )
    parser.add_argument(
        "--reference",
        type=Path,
        help="Word reference/template DOCX for Pandoc styles",
    )
    parser.add_argument(
        "--render-mermaid",
        action="store_true",
        help="Render missing diagram PNGs from assets/diagrams/source/*.mmd (requires Playwright)",
    )
    parser.add_argument(
        "--pdf",
        action="store_true",
        help="Also export print-ready A4 PDFs via Playwright Chromium alongside each DOCX",
    )
    parser.add_argument(
        "--skip-validate",
        action="store_true",
        help="Skip post-build content checks",
    )
    parser.add_argument(
        "--min-pngs",
        type=int,
        default=20,
        help="Minimum embedded PNG count for validation (default: 20)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    version = args.version or read_version()
    langs = ["en", "fa", "zh"] if args.lang == "all" else [args.lang]
    if args.output and len(langs) > 1:
        raise ValueError("--output cannot be used with --lang all; specify --lang en, fa, or zh")

    reference = resolve_reference(args.reference)
    assets_dir = ROOT / "_docx_assets" / "mermaid"
    assets_dir.mkdir(parents=True, exist_ok=True)

    for lang in langs:
        build_language(lang, version, reference, assets_dir, args)


if __name__ == "__main__":
    main()
