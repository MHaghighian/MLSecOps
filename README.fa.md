# مدل مرجع و راهنمای عملی MLSecOps

> **زبان‌ها / Languages:** [English (Default)](README.md) · **فارسی (Persian)** · [中文 (简体)](README.zh.md)

> **مدل مرجع و راهنمای مهندسی متن‌باز برای امنیت هوش مصنوعی، `LLM`، `RAG`، عامل‌های هوشمند (`Agentic AI`) و `MLOps` امن.**

[![Status](https://img.shields.io/badge/status-stable-blue)](i18n/fa/CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.1-lightgrey)](i18n/fa/CHANGELOG.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-mhaghighian.github.io%2FMLSecOps-blue)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-green.svg)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**مدل مرجع و راهنمای عملی MLSecOps** یک کتابچهٔ مهندسی متن‌باز است که نشان می‌دهد چگونه سیستم‌های هوش مصنوعی و یادگیری ماشین را از لحظهٔ گردآوری داده و آموزش مدل تا استقرار، پایش در محیط عملیاتی (`Production`)، پاسخ به رخداد (`SOC`) و حاکمیت سازمانی امن کنیم.

این پروژه یک **مدل کنترل ۱۰ مرحله‌ای (`CP 1–10`)**، **اسکیمای `JSON` برای `Evidence Pack`**، سیاست‌های آمادهٔ **`OPA/Conftest` (`Policy-as-Code`)** برای کنترل پذیرش (`Admission`) و الگوهای معماری **امن در طراحی (`Secure-by-Design`)** ارائه می‌دهد؛ همگی برای سیستم‌های واقعی `LLM`، `RAG`، عامل‌های هوشمند (`Agent`)، پروتکل `MCP`، زنجیرهٔ تأمین مدل و زیرساخت‌های `DevSecOps` متصل به هوش مصنوعی. توجه داشته باشید که این یک پروژهٔ متن‌باز مستقل است — نه مستندات یک محصول تجاری و نه استاندارد رسمی `OWASP`، `NIST` یا `ISO`.

**تازه با این مخزن آشنا شده‌اید؟** از [راهنمای شروع سریع](GETTING-STARTED.fa.md) (مرور اصطلاحات اصلی و مسیر مطالعه بر اساس نقش) شروع کنید و مستقیم سراغ میانهٔ فصل‌های ۷ یا ۱۲ نروید.

| | |
|---|---|
| **نسخهٔ آنلاین (پیشنهادی)** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **مخزن گیت‌هاب** | [github.com/MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) |
| **نویسندگان** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) |
| **وب‌سایت نگه‌دارنده** | [mhsec.me](https://mhsec.me) |
| **آخرین نسخه** | [v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) |
| **استناد (`DOI`)** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) |
| **OpenSSF** | [Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## این راهنما برای چه کسانی است؟

برای مهندسان امنیت، تیم‌های `ML` و `MLOps`، معماران سیستم و مدیران ریسک که به یک مرجع **عملی و قابل اجرا** برای امنیت هوش مصنوعی نیاز دارند. این راهنما بر پایهٔ استاندارد **`ISO/IEC 27090:2026`** تنظیم شده و با چارچوب‌های `MITRE ATLAS`، `NIST AI RMF / IR 8596`، `ISO/IEC 42001`، `OpenSSF Secure MLOps`، `CSA MAESTRO` و `OWASP` هم‌راستا شده است تا مستقیماً به کنترل‌های واقعی، شواهد ممیزی و برنامهٔ استقرار مرحله‌ای تبدیل شود.

---

## این راهنما چه چیزی اضافه می‌کند

این پروژه یک **معماری مرجع و مدل کنترل مستقل** ارائه می‌دهد که با استانداردهای **`ISO/IEC 27090:2026`**، `ISO/IEC 42001`، `MITRE ATLAS`، `NIST AI RMF / IR 8596`، `OpenSSF Secure MLOps`، `CSA MAESTRO` و `OWASP` تطبیق داده شده است. چهار دستاورد اصلی آن:

1. **ده نقطهٔ کنترل چرخهٔ عمر (`CP 1–10`):** زنجیرهٔ پیوسته‌ای از لحظهٔ ثبت تغییر تا استقرار، پایش زمان اجرا و `SOC`.
2. **تصمیم‌های مسدودکنندهٔ انتشار** در نقاط کنترل **۴، ۷ و ۸** (در سطح بلوغ ۲ به بالا، شکست `CP 7` جلوی انتشار را می‌گیرد) — و جدا از آن، **کنترل اجباری یکپارچگی و اصالت در `CP 9`** که هنگام استقرار، فایل مدل را دقیقاً با هش تاییدشده در `CP 8` مطابقت می‌دهد تا بین لحظهٔ تایید و لحظهٔ اجرا چیزی دست‌کاری یا جابه‌جا نشود (`TOCTOU`).
3. **`Evidence Pack` قابل ممیزی** برای هر نسخه — همراه با اسکیمای `JSON` ماشین‌خوان ([`schemas/`](schemas/fa/README.md))، سیاست‌های آمادهٔ `OPA/Conftest` برای پذیرش مدل و سرویس‌های `Kubernetes` ([`policies/`](policies/fa/README.md)) و ابزارهای سبک اسکن ایستا و بررسی کیفیت مخزن ([`scripts/`](scripts/README.md) · `tests/`).
4. **[مرجع پیاده‌سازی](chapters-fa/17-appendix-e-implementation-reference.md):** کارت‌های معماری، ماتریس تصمیم، الگوهای آماده، راهنماهای عملیات (`Playbook`) و چند معماری کامل و پیاده‌سازی‌شده به سبک **امن در طراحی (`Secure-by-Design`)** (`E.7`).

برای جزئیات بیشتر به [فصل ۱ — آنچه این راهنما فراتر از ISO/IEC 27090، OWASP، OpenSSF و NIST اضافه می‌کند](chapters-fa/01-intro.md#این-راهنما-چه-چیزی-فراتر-از-isoiec-27090-owasp-openssf-و-nist-اضافه-میکند) و [راهنمای شروع سریع](GETTING-STARTED.fa.md) سر بزنید.

---

## هم‌افزایی و مقایسه فنی مدل مرجع و راهنمای عملی MLSecOps v2.0.0 با استانداردهای بیرونی

این پروژه **روی شانهٔ** استانداردهای بین‌المللی، مرجع‌های جامعه‌محور و ابزارهای تخصصی امنیت ساخته شده و قصد جایگزینی آن‌ها را ندارد. در بخش‌های مشترک، مبنای اصلی **`ISO/IEC 27090:2026`** است و `OWASP`، `MITRE ATLAS`، `CSA`، `OpenSSF`، `NIST` و `Google SAIF` به‌عنوان مراجع مکمل نگاشت شده‌اند. از آنجا که استانداردهای بالادستی به‌طور آگاهانه **مستقل از ابزار و محصول** نوشته می‌شوند، این راهنما لایهٔ عملی و اجراییِ روی آن‌ها را فراهم می‌کند.

### نقشه فنی مکمل و هم‌افزا (`مدل مرجع و راهنمای عملی MLSecOps v2.0.0` در کنار چارچوب‌های بیرونی)

![مدل مرجع و راهنمای عملی MLSecOps v2.0.0 — نقشه هم‌افزایی و مقایسه فنی](assets/diagrams/standards-comparison-fa.png)

> نگاشت‌های بندبه‌بند و جدول‌های تطبیق دقیق با استانداردها در [`references/fa/STANDARDS-ALIGNMENT.md`](references/fa/STANDARDS-ALIGNMENT.md) و [`references/fa/AARM-ALIGNMENT.md`](references/fa/AARM-ALIGNMENT.md) نگهداری می‌شوند.

### نقاط قوت صادقانه و محدودیت‌های فعلی

**این مدل مرجع کجا بیشترین کاربرد و قوت را دارد؟**
- **دروازه‌های اجرایی واقعی (`CP 4 / 7 / 8 ↔ CP 9`):** به‌جای چک‌لیست‌های متنی و دستی، تست امنیتی و تطابق هش هنگام استقرار را به قراردادهای قابل اجرا در `CI/CD` تبدیل می‌کند.
- **فایل‌ها و الگوهای آمادهٔ اجرا:** اسکیمای استاندارد `Draft 2020-12` در [`schemas/`](schemas/fa/README.md) همراه با قالب `https://in-toto.io/Statement/v1` و پوشش امضای **`DSSE`** (`--emit-intoto` / `--emit-dsse`)، الگوهای ثبت اصالت **`Witness`** (`in-toto/witness`) و **`Archivista`** خصوصی ([راهنمای in-toto / Witness / Archivista](references/fa/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/fa/witness-README.md))، پروفایل انطباق `MLS-*` (سطوح `1` تا `3`)، سیاست‌های تست‌شدهٔ `OPA/Conftest` در [`policies/`](policies/fa/README.md) (هم برای `Evidence Pack` و هم برای سرویس‌های استنتاج `Kubernetes`) و یک اسکنر نمونهٔ بدون وابستگی برای هدر مدل‌ها و `MCP` ([`scripts/ai_security_scan.py`](scripts/README.md)) که روی یک مجموعه آزمون کنترل‌شده ([`references/EVALUATION-BENCHMARK.md`](references/fa/EVALUATION-BENCHMARK.md)) بررسی شده است.
- **پوشش کامل چرخهٔ عمر مدرن:** علاوه بر یادگیری ماشین کلاسیک، سناریوهای `Managed-API`، پیش‌آموزش و آموزش توزیع‌شده (`Pretraining-Distributed` برای کلاسترهای `DDP`/`FSDP`/`RLHF`/`DPO` در بخش `E.1.8`)، مدل‌های خودمیزبان، ایزوله‌سازی `KV Cache` (`PromptPeek`/`KV-Cloak`/`VReparo`)، پاک‌سازی بک‌آپ‌های دیتابیس برداری (`Vector DB`)، استنتاج محلی با `Docker Model Runner` (`E.1.7`) و پین کردن هش `MCP09` برای جلوگیری از تغییر مخفیانهٔ ابزارها (`Rug Pull`) را هم پوشش می‌دهد.

**محدودیت‌ها و کاستی‌های شناخته‌شده (صادقانه و شفاف):**
1. **پروژهٔ متن‌باز مستقل:** این راهنما حاصل کار یک پروژهٔ جامعه‌محور مستقل است؛ پشتوانهٔ اجماع رسمی نهادهای استانداردگذاری را ندارد و نمی‌توان از آن به‌عنوان مدرک یا گواهی رسمی `ISO`/`OWASP` استفاده کرد.
2. **آزمون کنترل‌شده در برابر دادهٔ واقعیِ طولانی‌مدت:** اسکریپت [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) و تست‌های واحد/منفی (`scripts/verify_repo.py`) عملکرد اسکنر، نبود خطای مثبت کاذب روی موارد مرزی انتخاب‌شده و دقت سیاست‌ها را روی سناریوهای آزمایشیِ شبیه‌سازی‌شده (مشابه `CVE`های واقعی) می‌سنجند (`12/12` نرخ شناسایی، `0/6` مثبت کاذب و `7/7` تست سیاست). این اعداد **تله‌متری میدانی چندسازمانی در محیط واقعی نیستند** و اسکنر نمونهٔ داخلی مکمل ابزارهای حرفه‌ای محیط تولید (`ModelScan`، `Garak`، `Promptfoo`، `Kyverno`، `Gitleaks`) است، نه جایگزین آن‌ها.
3. **محدودیت کپی‌رایت استانداردها و نگاشت‌های مفهومی:** [هم‌ترازی با استانداردها](references/fa/STANDARDS-ALIGNMENT.md) و [فصل ۱۵](chapters-fa/15-conclusion-appendix.md#پیوست-ارجاع-متقابل-بندهای-isoiec-270902026) موضوع بندها و نیازمندی‌های **`ISO/IEC 27090:2026`**، **`ISO/IEC 42001`**، **`OWASP AISVS` (`C1–C12`)**، **`CSA MAESTRO` (`L1–L7`)**، **`NIST IR 8596`** و **`MITRE ATLAS`** را تطبیق می‌دهند. متن اصلی بندهای `ISO/IEC` به دلیل کپی‌رایت در اینجا نقل نمی‌شود و نگاشت `Google SAIF` / `NIST AI 600-1` در سطح مفهومی باقی می‌ماند.
4. **امنیت سخت‌افزار و تراشه خارج از دامنه است:** بخش `E.1.8` امنیت کلاسترهای `GPU` چندگرهیِ تحت مدیریت خود سازمان (ایزوله‌سازی `NCCL`/`RoCE`، تایید اصالت گره‌ها، امضای چک‌پوینت و گیت‌های اعتبارسنجی `SFT` تا `DPO`) را پوشش می‌دهد؛ اما طراحی و ساخت سخت‌افزار/تراشه در لایهٔ زیرین، همچنان در محدودهٔ مسئولیت ارائه‌دهندهٔ ابر قرار می‌گیرد.

---

## موضوعات پوشش‌داده‌شده

| حوزه | محورها و فصل‌ها |
|------|------------------|
| **MLSecOps و مدل‌سازی تهدید** | تعریف دامنه، تحلیل ریسک، تهدیدهای هوش مصنوعی خودمختار |
| **امنیت داده و حریم خصوصی** | دادهٔ آموزش، `PII`، محرمانگی داده‌های بازیابی‌شده و افزونه‌شده در `RAG` |
| **زنجیرهٔ تأمین `AI / ML`** | فایل‌های مدل، اصالت و منشأ (`Provenance`)، امضای دیجیتال |
| **چرخهٔ عمر امن `ML`** | ده نقطهٔ کنترل، تصمیم‌های انتشاری قابل پیاده‌سازی در `CI/CD`، `Evidence Pack` |
| **امنیت `LLM` و `RAG`** | دروازه (`Gateway`)، گاردریل‌ها، تزریق پرامپت، کنترل دسترسی (`ACL`) در بازیابی |
| **هوش مصنوعی عاملی و `MCP`** | سیاست دسترسی ابزارها، دروازهٔ نیت (`Intent Gate`)، اجرای محدود و سندباکس‌شده |
| **زمان اجرا و `SOC`** | پایش مستمر، کشف تهدید، پاسخ به رخداد |
| **حاکمیت و انطباق** | شواهد ممیزی، نقشهٔ راه بلوغ، الگوهای استقرار در `Kubernetes` |

---

## چرا MLSecOps؟

`DevSecOps` سنتی ابزارها و قواعد لازم برای ایمن‌سازی فایل‌های مدل، دادهٔ آموزش، `LLM`ها، سیستم‌های `RAG`، عامل‌های هوشمند و رفتار غیرقطعی زمان اجرا را ندارد.

**`MLSecOps`** همین اصول خوب قبلی را با کنترل‌های ویژهٔ هوش مصنوعی، شواهد ممیزی و حاکمیت چرخهٔ عمر تکمیل می‌کند — بدون آنکه نیاز باشد پلتفرم `CI/CD` یا `MLOps` فعلی خود را عوض کنید.

---

## ویژگی‌های کلیدی

- **مدل کنترل ۱۰ مرحله‌ای** همراه با تصمیم‌های مسدودکنندهٔ انتشار (هش تاییدشده در `CP 8` که هنگام پذیرش در `CP 9` بررسی می‌شود)
- روش‌شناسی **`Evidence Pack`** برای هر نسخه — همراه با اسکیمای `JSON` در [`schemas/`](schemas/fa/README.md) و سیاست‌های `OPA` در [`policies/`](policies/fa/README.md)
- **[مرجع پیاده‌سازی](chapters-fa/17-appendix-e-implementation-reference.md)** شامل کارت‌های معماری، الگوهای آماده و راهنماهای عملیات
- **نگاشت تهدید، کنترل و ابزار** ([فصل ۱۲](chapters-fa/12-threat-control-tools-map.md))
- امنیت **`LLM`، `RAG`، عامل (`Agent`) و `MCP`** ([فصل ۷](chapters-fa/07-llm-rag-security.md) · [فصل ۸](chapters-fa/08-agentic-ai-security.md))
- **زنجیرهٔ تأمین هوش مصنوعی** و امنیت فایل‌های مدل ([فصل ۵](chapters-fa/05-model-artifact-supply-chain.md))
- الگوهای مرجع **`Kubernetes`** ([فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md))
- یکپارچه‌سازی با `SOC`، حاکمیت، مطالعات موردی واقعی و نقشهٔ راه بلوغ

---

## شروع سریع

| | |
|---|---|
| **مطالعه آنلاین** | [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/) — راهنمای کامل با جستجو و فهرست |
| **Markdown** | [فهرست مطالب](chapters-fa/TABLE-OF-CONTENTS.md) · [فصل ۱](chapters-fa/01-intro.md) |
| **مسیرهای نقش‌محور** | [GETTING-STARTED.fa.md](GETTING-STARTED.fa.md) |
| **مشارکت** | [CONTRIBUTING.md](CONTRIBUTING.md) · [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) |

| نقش | مسیر پیشنهادی |
|------|------------|
| مدیر فنی / مدیر ریسک | [فصل ۱](chapters-fa/01-intro.md) ← [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۱۴](chapters-fa/14-maturity-roadmap.md) |
| مهندس امنیت | [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| تیم `ML / MLOps` | [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) |
| تیم `LLM / RAG / Agent` | [فصل ۷](chapters-fa/07-llm-rag-security.md) ← [فصل ۸](chapters-fa/08-agentic-ai-security.md) |
| استقرار در محیط عملیاتی | [پیوست E](chapters-fa/17-appendix-e-implementation-reference.md) ← [فصل ۶](chapters-fa/06-pipeline.md) |

وضعیت پروژه، نقشهٔ راه و حاکمیت: [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [CHANGELOG.md](CHANGELOG.md) · [DCO.md](DCO.md).

---

## معماری

نمای کلی چرخهٔ عمر کنترلی (جزئیات در [فصل ۶](chapters-fa/06-pipeline.md)):

![مدل کنترل چرخه عمر MLSecOps — ده نقطه کنترل از آغاز تغییر تا پایش و تصمیم‌های انتشار](assets/diagrams/01-intro_02.png)

**دامنهٔ پوشش:** `ML` کلاسیک · `LLM` · `RAG` · سرویس‌های `API` مدیریت‌شده · عامل‌ها (`Agents`) · `MCP` · `Shadow AI` · زنجیرهٔ تأمین · زمان اجرا · `SOC` · حاکمیت · الگوهای `Kubernetes`.

---

## دریافت‌ها

**آخرین انتشار:** **v2.0.1** · [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780)

| قالب | پیوند |
|--------|------|
| **وب‌سایت مستندات** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **Markdown** | پوشهٔ `chapters-fa/` (فارسی) و `chapters-en/` (انگلیسی) در همین مخزن |
| **کد منبع (`ZIP`)** | [آرشیو v2.0.1](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) |

تمام نسخه‌ها: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases). فایل‌های آمادهٔ **`DOCX`** (و **`PDF`** در صورت موفقیت تبدیل) به‌همراه `HANDBOOK-SHA256SUMS.txt` روی تگ‌های جدید `v*.*.*` از طریق [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml) منتشر می‌شوند. برای نسخه‌های قدیمی‌تر (`v1.1.1` تا `v1.3.0`) یا خروجی سفارشی می‌توانید نسخهٔ Word را خودتان روی سیستم بسازید.

### ساخت DOCX توسط خودتان

تولید نسخهٔ چاپی Word از فایل‌های Markdown:

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

**خروجی:** `dist/MLSecOps-Reference-Model-v{version}.docx` (نسخه از [CITATION.cff](CITATION.cff) خوانده می‌شود). سپس در صورت نیاز می‌توانید از Word یا `Pandoc` خروجی `PDF` بگیرید.

| گزینه | کاربرد |
|--------|---------|
| `--render-mermaid` | تبدیل فایل‌های `assets/diagrams/source/*.mmd` به تصاویر `PNG` جاافتاده (با استفاده از Chrome یا Edge سیستم) |
| `--reference path/to/file.docx` | استفاده از قالب سبک Word دلخواه |
| `--output path/to/file.docx` | تعیین مسیر خروجی سفارشی |
| `--skip-validate` | رد کردن بررسی‌های صحت محتوا پس از ساخت |

ساخت فایل توسط **`Pandoc`** با الگوی Word پروژه (`scripts/templates/reference.docx` یا دریافت خودکار از [DOCX نسخهٔ v1.0.0](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) در نخستین اجرا) انجام می‌شود. جزئیات: [scripts/templates/README.md](scripts/templates/README.md) و چک‌لیست انتشار: [RELEASING.md](RELEASING.md).

### بررسی محلی طرح‌واره‌ها، سیاست‌ها و کنترل‌های ایستا

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

برای مشاهدهٔ فهرست قواعد اسکنر (`MCP-*` / `MODEL-*`) به [scripts/README.md](scripts/README.md) و برای راهنمای استفاده از سیاست‌های پذیرش به [policies/README.md](policies/fa/README.md) مراجعه کنید.

---

## پرسش‌های متداول

| پرسش | پاسخ |
|----------|--------|
| **MLSecOps چیست؟** | مجموعه‌ای از اصول و کنترل‌های امنیتی برای تمام چرخهٔ عمر `ML/AI` — یعنی گسترش `DevSecOps` به داده، مدل، `LLM`، `RAG`، عامل‌ها و زمان اجرا. |
| **آیا این سند رسمی `OWASP` یا `NIST` است؟** | خیر. با آن‌ها هم‌راستا و نگاشت شده است، اما یک راهنمای متن‌باز مستقل تحت مجوز `CC BY-SA 4.0` است. |
| **مطالعه را از کجا شروع کنم؟** | [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/)، [راهنمای شروع سریع](GETTING-STARTED.fa.md) یا [فصل ۱](chapters-fa/01-intro.md). |
| **چگونه به این اثر استناد کنم؟** | از [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) یا فایل [CITATION.cff](CITATION.cff) استفاده کنید. |

---

## ساختار مخزن

```text
MLSecOps/
├── chapters-en/          # Guide chapters (English, Ch. 1–16 + Appendix E + TOC)
├── assets/diagrams/      # Diagram PNGs and Mermaid source (.mmd / .svg)
├── policies/             # OPA / Conftest Policy-as-Code (Evidence Pack + k8s/)
├── schemas/              # Machine-readable Evidence Pack JSON Schema + examples
├── references/           # Complementary alignment docs (e.g. AARM)
├── releases/             # Release notes bodies & historical release index
├── scripts/              # Build, verification & zero-dep AI security scan tooling
├── tests/                # Targeted unit tests for scanner & verification checks
├── dist/                 # Local DOCX/PDF output (gitignored)
├── GETTING-STARTED.md    # Role-based reading paths
├── CITATION.cff          # Citation metadata (DOI)
├── CHANGELOG.md
└── .github/workflows/    # Pages deploy, docs CI, DCO, pip-audit, releases, artifacts
```

---

## بازخورد جامعه

از نقد، بررسی فنی و پیشنهادهای متخصصان این حوزه همیشه استقبال می‌کنیم.

- **گزارش خطا یا اشکال:** [ثبت یک Issue](https://github.com/MHaghighian/MLSecOps/issues)
- **پیشنهاد یا بحث فنی:** [GitHub Discussions](https://github.com/MHaghighian/MLSecOps/discussions)
- **ارسال Pull Request:** راهنمای [CONTRIBUTING.md](CONTRIBUTING.md) را ببینید

اگر راهنما را مرور کردید و مایل بودید، می‌توانیم نامتان را (فقط با اجازهٔ خودتان) در فهرست **بازبین‌های جامعه (`Community reviewers`)** ثبت کنیم.

**معرفی پروژه به دیگران:** اگر این منبع برایتان مفید بود، لینک دادن به آن در لینکدین، وبلاگ‌ها یا گروه‌های تخصصی کمک می‌کند مهندسان بیشتری آن را پیدا کنند.

---

## استناد به این اثر

برای فرادادهٔ ساختاریافته به [CITATION.cff](CITATION.cff) مراجعه کنید.

**نویسندگان:** [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.1).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```

---

## چارچوب‌های ارجاع‌شده

- **ISO/IEC 27090:2026** (*Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems* — مبنای اصلی امنیت هوش مصنوعی)
- `ISO/IEC 42001` · `ISO/IEC 23894` · `ISO/IEC 27001 / 27002`
- `MITRE ATLAS`
- `NIST AI RMF` · `NIST Cyber AI Profile` (`IR 8596 iprd`)
- `OpenSSF MLSecOps Whitepaper (2025)`
- `CSA MAESTRO` & `CSA AARM` — [هم‌ترازی AARM](references/fa/AARM-ALIGNMENT.md) (امنیت زمان اجرای عامل‌ها؛ نگاشت مکمل)
- `OWASP AI Exchange` (https://owaspai.org/ — همراه باز جامعه و مشارکت‌کننده در `ISO/IEC 27090`) · `OWASP LLM Top 10 (2025)` · `OWASP Agentic / MCP` · `OWASP ML Top 10` (پیش‌نویس)
- `EU AI Act`

---

## مشارکت · مجوز

| | |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | راهنمای مشارکت |
| [LICENSE](LICENSE) | `CC BY-SA 4.0` |
| [SECURITY.md](SECURITY.md) | گزارش مشکلات امنیتی مخزن |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | مرامنامهٔ رفتار جامعه |

پرسش‌ها: [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions).
