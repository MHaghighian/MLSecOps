# 🛡️ مدل مرجع و راهنمای عملی MLSecOps

> **🌐 زبان‌ها:** [English (Default)](README.md) · **فارسی (Persian)** · [中文 (简体)](README.zh.md)

[![Status](https://img.shields.io/badge/status-stable-2563eb?style=flat-square)](i18n/fa/CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.1-475569?style=flat-square)](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-online-0ea5e9?style=flat-square)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-16a34a?style=flat-square)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**یک راهنمای مهندسی متن‌باز و قابل اجرا برای امنیت سیستم‌های `AI`، `ML`، `LLM`، `RAG`، عامل‌های هوشمند (`Agentic AI`)، پروتکل `MCP` و آموزش توزیع‌شده در سراسر چرخهٔ عمر.**

سیستم `DevSecOps` سنتی برای پوشش داده آموزش، فایل‌های مدل، رفتار غیرقطعی `LLM` و عامل‌ها، و اصالت زمان اجرا کافی نیست. این راهنما بدون نیاز به تعویض پلتفرم `CI/CD` یا `MLOps` فعلی شما، یک **مدل کنترل ۱۰ مرحله‌ای (`CP 1–10`)**، **اسکیمای ماشین‌خوان `Evidence Pack`**، **سیاست‌های پذیرش `OPA/Conftest`** و الگوهای **امن در طراحی (`Secure-by-Design`)** را هم‌راستا با **`ISO/IEC 27090:2026`** اضافه می‌کند.

> **ℹ️ پروژهٔ متن‌باز مستقل:** این مخزن یک مدل مرجع و راهنمای عملی مستقل است — نه مستندات یک محصول تجاری و نه استاندارد رسمی `OWASP`، `NIST` یا `ISO`.

| | |
|---|---|
| 📖 **مطالعهٔ آنلاین** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *(پیشنهادی — جستجو، فهرست و سه‌زبانه)* |
| 🏷️ **آخرین نسخه** | [v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) · [نسخه‌های DOCX و PDF (فارسی / انگلیسی / چینی)](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) |
| ✍️ **نویسندگان** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) · [mhsec.me](https://mhsec.me) |
| 📚 **استناد (`DOI`)** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) · [CITATION.cff](CITATION.cff) |
| ✅ **اعتبارسنجی** | [OpenSSF Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## ✨ محتوای اصلی مخزن

طراحی‌شده برای **مهندسان امنیت، تیم‌های `ML / MLOps`، معماران سیستم و مدیران ریسک** که به‌جای چک‌لیست‌های صرفاً متنی، کنترل‌های قابل اجرا نیاز دارند:

1. **🔄 مدل کنترل چرخهٔ عمر (`CP 1–10`)** — یک زنجیرهٔ کنترلی پیوسته از ثبت تغییر تا آموزش، انتشار، پایش زمان اجرا و `SOC`.
2. **🚦 دروازه‌های انتشار متصل به هش (`CP 4 / 7 / 8 ↔ CP 9`)** — تصمیم‌های مسدودکننده در `CP 4`، `7` و `8` (در سطح بلوغ ۲ به بالا، `CP 7` مسدودکننده است) که هنگام استقرار (`CP 9`) دقیقاً با هش تاییدشده در `CP 8` سنجیده می‌شوند تا شکاف `TOCTOU` بسته شود.
3. **🧩 شواهد و انطباق قابل اجرا** — اسکیمای `Draft 2020-12` برای **`Evidence Pack`** ([`schemas/`](schemas/fa/README.md))، الگوهای **`in-toto` v1 + `DSSE` + `Witness` / `Archivista`** ([راهنما](references/fa/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/fa/witness-README.md))، پروفایل انطباق `MLS-*` (سطوح ۱ تا ۳)، سیاست‌های `OPA/Conftest` و `Kubernetes` ([`policies/`](policies/fa/README.md)) و اسکنر ایستای بدون وابستگی ([`scripts/`](scripts/README.md)).
4. **🏗️ مرجع پیاده‌سازی ([پیوست E](chapters-fa/17-appendix-e-implementation-reference.md))** — کارت‌های معماری، ماتریس تصمیم، `Playbook`ها، آموزش توزیع‌شده در `E.1.8` (`DDP`/`FSDP`/`RLHF`/`DPO`)، استنتاج محلی `Docker Model Runner` (`E.1.7`) و معماری‌های کامل **امن در طراحی** (`E.7`).

![مدل کنترل چرخه عمر MLSecOps — ده نقطه کنترل از آغاز تغییر تا پایش و تصمیم‌های انتشار](assets/diagrams/01-intro_02.png)

### نقشهٔ پوشش موضوعات

| حوزه | دامنه و فصل‌های کلیدی |
|---|---|
| 🎯 **مدل‌سازی تهدید و دامنه** | سطوح ریسک، تهدیدهای هوش مصنوعی کلاسیک و خودمختار · [فصل ۱](chapters-fa/01-intro.md) · [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) |
| 🔐 **امنیت داده و حریم خصوصی** | یکپارچگی دادهٔ آموزش، `PII`، محرمانگی افزونه‌سازی، ابطال بک‌آپ `Vector DB` |
| 📦 **زنجیرهٔ تأمین `AI / ML`** | قالب‌های فایل مدل، اصالت، امضا، بررسی `Pickle` / `GGUF` / `ONNX` · [فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) |
| ⚙️ **پایپ‌لاین و دروازه‌های انتشار** | ده نقطهٔ کنترل، `Evidence Pack`، اعمال در `CI/CD` · [فصل ۶](chapters-fa/06-pipeline.md) |
| 💬 **امنیت `LLM` و `RAG`** | دروازهٔ `AI`، گاردریل‌ها، تزریق پرامپت، `ACL` بازیابی، ایزوله‌سازی `KV Cache` · [فصل ۷](chapters-fa/07-llm-rag-security.md) |
| 🤖 **هوش مصنوعی عاملی و `MCP`** | سیاست ابزارها، دروازهٔ نیت (`Intent Gate`)، پین کردن اسکیما (`MCP09`)، اجرای محدود · [فصل ۸](chapters-fa/08-agentic-ai-security.md) |
| 📡 **زمان اجرا، `SOC` و نگاشت** | تله‌متری، کشف تهدید، پاسخ به رخداد، ماتریس تهدید/کنترل/ابزار · [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| 🏛️ **حاکمیت و `Kubernetes`** | نقشهٔ راه بلوغ، امن‌سازی `vLLM`/کلاستر، شواهد انطباق · [فصل ۱۴](chapters-fa/14-maturity-roadmap.md) · [فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md) |

> برای درک کامل تفاوت و منطق طراحی، [فصل ۱ — آنچه این راهنما فراتر از ISO/IEC 27090، OWASP، OpenSSF و NIST اضافه می‌کند](chapters-fa/01-intro.md#این-راهنما-چه-چیزی-فراتر-از-isoiec-27090-owasp-openssf-و-nist-اضافه-میکند) را بخوانید.

---

## 🚀 شروع مطالعه

تازه وارد مخزن شده‌اید؟ از [**راهنمای شروع سریع**](GETTING-STARTED.fa.md) (اصطلاحات و مسیرهای یادگیری) شروع کنید یا مستقیم [**فهرست کامل مطالب**](chapters-fa/TABLE-OF-CONTENTS.md) را ببینید.

| نقش | مسیر پیشنهادی |
|---|---|
| 👔 **مدیر فنی / مدیر ریسک** | [فصل ۱](chapters-fa/01-intro.md) ← [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۱۴](chapters-fa/14-maturity-roadmap.md) |
| 🛡️ **مهندس امنیت** | [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| ⚙️ **تیم `ML / MLOps`** | [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) |
| 🤖 **توسعه‌دهندهٔ `LLM / RAG / Agent`** | [فصل ۷](chapters-fa/07-llm-rag-security.md) ← [فصل ۸](chapters-fa/08-agentic-ai-security.md) |
| 🏗️ **استقرار در محیط عملیاتی** | [پیوست E](chapters-fa/17-appendix-e-implementation-reference.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md) |

---

## 🧭 هم‌راستایی با استانداردها

این راهنما **بر پایهٔ** استانداردهای بین‌المللی و مراجع معتبر جامعه ساخته شده و جایگزین آن‌ها نیست. در بخش‌های مشترک، **`ISO/IEC 27090:2026`** مبنای فنی اصلی است و با **`OWASP`**، **`MITRE ATLAS`**، **`CSA MAESTRO / AARM`**، **`OpenSSF`**، **`NIST`**، **`ISO/IEC 42001`** و **`EU AI Act`** تطبیق داده شده است.

![مدل مرجع و راهنمای عملی MLSecOps — نقشه هم‌افزایی و مقایسه فنی](assets/diagrams/standards-comparison-fa.png)

**نگاشت‌های دقیق و شواهد:** [هم‌ترازی با استانداردها](references/fa/STANDARDS-ALIGNMENT.md) · [هم‌ترازی CSA AARM](references/fa/AARM-ALIGNMENT.md) · [راهنمای in-toto / Witness / Archivista](references/fa/INTOTO-WITNESS-ARCHIVISTA.md) · [بنچمارک کنترل‌شده](references/fa/EVALUATION-BENCHMARK.md) · [ارجاع متقابل بندهای ISO/IEC 27090](chapters-fa/15-conclusion-appendix.md#پیوست-ارجاع-متقابل-بندهای-isoiec-270902026)

<details>
<summary><b>⚖️ نقاط قوت صادقانه و محدودیت‌های شناخته‌شده</b></summary>

**بخش‌های قوی:**
- تبدیل دروازه‌های `CP 4 / 7 / 8 ↔ CP 9` به قراردادهای قابل اجرا با `JSON Schema` و سیاست‌های `OPA/Conftest`.
- قالب‌های استاندارد `in-toto` v1 + `DSSE`، سیاست‌های `Witness` و الگوی ذخیره‌سازی خصوصی `Archivista`.
- پوشش چرخهٔ عمر مدرن: `ML` کلاسیک، `Managed-API`، آموزش توزیع‌شده (`DDP`/`FSDP`/`RLHF`/`DPO`)، ایزوله‌سازی `KV Cache`، ابطال بک‌آپ `Vector DB`، `Docker Model Runner` و پین کردن `MCP09`.

**محدودیت‌های شفاف:**
- **پروژهٔ متن‌باز مستقل:** پشتوانهٔ نهاد استانداردگذاری رسمی ندارد و گواهی `ISO`/`OWASP` محسوب نمی‌شود.
- **آزمون کنترل‌شده، نه تله‌متری میدانی:** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) روی سناریوهای آزمایشی مشابه `CVE` (`12/12` نرخ شناسایی، `0/6` مثبت کاذب و `7/7` دقت سیاست) اجرا می‌شود و جایگزین ابزارهای حرفه‌ای محیط تولید (`ModelScan`، `Garak`، `Promptfoo`، `Kyverno`، `Gitleaks`) نیست.
- **کپی‌رایت و عمق نگاشت:** متن اصلی بندهای `ISO/IEC` بازنشر نمی‌شود؛ نگاشت `Google SAIF` / `NIST AI 600-1` مفهومی است.
- **سخت‌افزار و تراشه خارج از دامنه:** بخش `E.1.8` امنیت کلاستر `GPU` تحت مدیریت سازمان را پوشش می‌دهد، نه ساخت تراشه در لایهٔ ابر.

</details>

**چارچوب‌های ارجاع‌شده:** `ISO/IEC 27090:2026` · `ISO/IEC 42001` · `ISO/IEC 23894` · `ISO/IEC 27001/27002` · `MITRE ATLAS` · `NIST AI RMF` & `IR 8596` · `OpenSSF Secure MLOps (2025)` · `CSA MAESTRO` & `AARM` · [`OWASP AI Exchange`](https://owaspai.org/), `LLM Top 10 (2025)`, `AISVS (C1–C12)`, `Agentic / MCP`, `ML Top 10` · `EU AI Act`

---

## 📥 دریافت‌ها و فایل‌های انتشار

آخرین نسخهٔ پایدار: **[v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)** · همهٔ نسخه‌ها: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

| نسخه / فایل | پیوندها |
|---|---|
| 🌐 **وب‌سایت مستندات** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *(فارسی / انگلیسی / چینی)* |
| 🇮🇷 **نسخهٔ فارسی** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.pdf) · `chapters-fa/` |
| 🇬🇧 **نسخهٔ انگلیسی** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.pdf) · `chapters-en/` |
| 🇨🇳 **نسخهٔ چینی (中文)** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.pdf) · `chapters-zh/` |
| 📦 **سورس و اصالت** | [`ZIP نسخهٔ v2.0.1`](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) · [`SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS) · [`امضای Sigstore`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS.sigstore.json) · [`HANDBOOK-SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/HANDBOOK-SHA256SUMS.txt) |

فایل‌های `DOCX`/`PDF` و هش‌ها روی تگ‌های `v*.*.*` به‌صورت خودکار توسط [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml) ساخته می‌شوند. برای بررسی امضای `Sigstore` به [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md) سر بزنید.

---

## 🧪 بررسی محلی و ساخت

بررسی اسکیماها، سیاست‌های `Rego`، بنچمارک اسکنر و بیلد کامل سایت سه‌زبانهٔ `MkDocs`:

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

<details>
<summary><b>📄 ساخت محلی DOCX از Markdown</b></summary>

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

خروجی در `dist/MLSecOps-Reference-Model-v{version}.docx` ذخیره می‌شود (نسخه از [CITATION.cff](CITATION.cff) خوانده می‌شود). گزینه‌ها: `--render-mermaid`، `--reference`، `--output` و `--skip-validate`. ساخت با **`Pandoc`** و قالب `scripts/templates/reference.docx` انجام می‌شود ([جزئیات قالب](scripts/templates/README.md) · [چک‌لیست انتشار](RELEASING.md)).

</details>

فهرست قواعد اسکنر (`MCP-*` / `MODEL-*`): [scripts/README.md](scripts/README.md) · راهنمای سیاست‌ها: [policies/fa/README.md](policies/fa/README.md).

---

## 🗂️ ساختار مخزن

```text
MLSecOps/
├── chapters-fa/          # کتابچهٔ فارسی (فصل ۱ تا ۱۶، پیوست E و فهرست)
├── chapters-en/          # کتابچهٔ انگلیسی
├── chapters-zh/          # کتابچهٔ چینی ساده‌شده
├── i18n/                 # مستندات محلی‌سازی‌شده پروژه (fa/, zh/)
├── assets/diagrams/      # نمودارهای PNG محلی‌سازی‌شده و سورس Mermaid (.mmd/.svg)
├── schemas/              # اسکیماهای JSON (Evidence Pack, in-toto v1, DSSE) و نمونه‌ها
├── policies/             # سیاست‌های OPA/Conftest (Evidence Pack, k8s/, witness/)
├── references/           # نگاشت استانداردها، AARM، in-toto/Witness و بنچمارک
├── releases/             # یادداشت‌های انتشار و تاریخچهٔ نسخه‌ها
├── scripts/              # ابزارهای ساخت، اعتبارسنجی و اسکنر ایستای بدون وابستگی
├── tests/                # تست‌های واحد اسکنر و کنترل‌های مخزن
├── GETTING-STARTED*.md   # مسیرهای مطالعهٔ نقش‌محور (EN / FA / ZH)
├── CITATION.cff          # فرادادهٔ استناد (DOI)
├── CHANGELOG.md          # تاریخچهٔ کامل تغییرات
└── .github/workflows/    # pages, handbook-artifacts, release, dependency-audit
```

---

## ❓ پرسش‌های متداول

| پرسش | پاسخ |
|---|---|
| **MLSecOps چیست؟** | کنترل‌های امنیتی چرخهٔ عمر `AI/ML` — گسترش `DevSecOps` به داده، مدل، `LLM`، `RAG`، عامل‌ها و زمان اجرا. |
| **آیا این سند رسمی `OWASP`، `NIST` یا `ISO` است؟** | خیر؛ با آن‌ها نگاشت شده اما یک راهنمای متن‌باز مستقل با مجوز `CC BY-SA 4.0` است. |
| **از کجا شروع کنم؟** | [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/)، [شروع سریع](GETTING-STARTED.fa.md) یا [فصل ۱](chapters-fa/01-intro.md). |
| **چگونه استناد کنم؟** | از [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) یا فایل [CITATION.cff](CITATION.cff) استفاده کنید. |

---

## 🤝 جامعه، استناد و مجوز

- **بازخورد و مشارکت:** [ثبت Issue](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) · [CONTRIBUTING.md](CONTRIBUTING.md)
- **حاکمیت و سیاست‌ها:** [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [DCO.md](DCO.md) · [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [CHANGELOG.md](CHANGELOG.md)
- **مجوز:** [CC BY-SA 4.0](LICENSE)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.1).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```
