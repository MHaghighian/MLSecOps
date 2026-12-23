# راهنمای شروع سریع

> **زبان‌ها / Languages:** [English (Default)](GETTING-STARTED.md) · **فارسی (Persian)** · [中文 (简体)](GETTING-STARTED.zh.md)

نقطهٔ شروع سریع برای مطالعه و استفاده از **مدل مرجع و راهنمای عملی MLSecOps**.  
فهرست کامل همهٔ فصل‌ها و بخش‌ها: [TABLE-OF-CONTENTS.md](chapters-fa/TABLE-OF-CONTENTS.md).

> **قبل از رفتن سراغ فصل‌ها، این کادر را بخوانید.** این مخزن یک **مدل مرجع و معماری کنترل متن‌باز** برای امنیت هوش مصنوعی است و نمونه‌های قابل‌اجرا مانند اسکیمای [`schemas/`](schemas/fa/README.md) و سیاست‌های [`policies/`](policies/fa/README.md) را در اختیار شما می‌گذارد — اما نه یک ابزار `CI/CD` آمادهٔ نصب است و نه گواهی رسمی `ISO`/`EU`. جدول‌ها، اسکیماها و مثال‌های ابزار را متناسب با زیرساخت و نیاز سازمان خودتان تنظیم کنید.

---

## اصطلاحات در ۶۰ ثانیه

| اصطلاح | منظور دقیق چیست | منظور **نیست** |
|------|--------|-------------------|
| **نقطهٔ کنترل (`CP`) ۱ تا ۱۰** | محل ثبت شواهد یا تصمیم‌گیری امنیتی در چرخهٔ عمر ([فصل ۶](chapters-fa/06-pipeline.md)) | یک `Job` اجباری در Jenkins یا GitHub Actions |
| **تصمیم‌های انتشار** | **`CP 4`، `7` و `8`** — تصمیم سیاست‌محور برای تایید یا رد انتشار (`Go / No-Go`) | امضا کردن فایل یا گرفتن اسنپ‌شات پیکربندی |
| **کنترل یکپارچگی و اصالت** | **`CP 9`** — اگر امضا، گواهی اصالت یا اسنپ‌شات پیکربندی `API` مدیریت‌شده وجود نداشته باشد یا با هش تاییدشده نخواند، **ذخیره‌سازی و استقرار را متوقف می‌کند** | چهارمین تصمیم سیاستی از جنس ۴، ۷ و ۸ |
| **سطح بلوغ ۱ / ۲ / ۳** | میزان استحکام و پختگی برنامهٔ امنیتی تیم ([فصل ۱۴](chapters-fa/14-maturity-roadmap.md)) | گواهی‌نامهٔ رسمی `ISO` یا اتحادیهٔ اروپا |
| **`Evidence Pack`** | بستهٔ مستندات و شواهد ممیزی برای هر نسخه ([فصل ۱۱](chapters-fa/11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست)) | یک محصول نرم‌افزاری که از این مخزن دانلود کنید |
| **`Baseline` (معیارها)** | نسخهٔ مرجع و امضاشدهٔ مدل یا شاخص‌ها برای مقایسه و کشف افت کیفیت | فهرست حداقل کنترل‌های اجباری (که به آن «حداقل خط مبنای امنیتی» می‌گوییم) |

خلاصهٔ کامل قواعد تصمیم‌گیری: [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار).

---

## ابتدا کدام چارچوب؟

| دقیقاً دنبال چه چیزی هستید؟ | از اینجا شروع کنید |
|-----------|------------|
| استاندارد رسمی امنیت سایبری هوش مصنوعی (تهدیدها، رخدادها و بده‌بستان‌های امنیتی) | **`ISO/IEC 27090:2026`** (بندهای ۵ تا ۷ و پیوست‌های A تا C) |
| مرجع آزاد و جامعه‌محور برای تهدیدها و کنترل‌ها | [OWASP AI Exchange](https://owaspai.org) (مشارکت‌کنندهٔ اصلی در `ISO/IEC 27090`) |
| اینکه دقیقاً کجا انتشار را متوقف کنیم و چه شواهدی نگه داریم | **همین راهنما** ([فصل ۶](chapters-fa/06-pipeline.md)، [پیوست E](chapters-fa/17-appendix-e-implementation-reference.md)) |
| مدیریت ریسک سازمانی، `AIMS` یا ساختار `CSF` | `ISO/IEC 42001` / `NIST AI RMF`؛ و برای تحلیل شکاف اختیاری: `NIST IR 8596` (**پیش‌نویس `iprd` — گواهی رسمی نیست**) |
| نمونه ابزارها (قرار نیست همه را نصب کنید!) | [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) — فقط بر اساس برچسب بلوغ و نیاز خودتان انتخاب کنید |

توضیح بیشتر دربارهٔ نسبت این مراجع با هم: [فصل ۱ — ارتباط با ISO/IEC 27090:2026](chapters-fa/01-intro.md#رابطه-با-isoiec-270902026) · [ارتباط با OWASP AI Exchange](chapters-fa/01-intro.md#رابطه-با-owasp-ai-exchange).

---

## شروع سریع (۵ دقیقه)

1. [چرا این راهنما اهمیت دارد](chapters-fa/01-intro.md#چرا-این-راهنما-اهمیت-دارد) را بخوانید (فصل ۱)
2. نگاهی به [آنچه این راهنما اضافه می‌کند](chapters-fa/01-intro.md#این-راهنما-چه-چیزی-فراتر-از-isoiec-27090-owasp-openssf-و-nist-اضافه-میکند) بیندازید (فصل ۱)
3. [ماتریس سطح حمله](chapters-fa/02-scope-risk-threat-model.md#ماتریس-سطح-حمله) را مرور کنید (فصل ۲)
4. [نقاط کنترل چرخهٔ عمر](chapters-fa/06-pipeline.md#نقاط-کنترلی-چرخه-حیات) و [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار) را ببینید (فصل ۶)
5. [نگاشت اصلی تهدید، کنترل و ابزار](chapters-fa/12-threat-control-tools-map.md#نگاشت-اصلی) را باز کنید (فصل ۱۲)

---

## تازه‌وارد در امنیت هوش مصنوعی هستید؟

اگر تازه وارد این حوزه شده‌اید، این ترتیب مطالعه بهترین تصویر کلان را به شما می‌دهد:

1. [فصل ۱ — مقدمه](chapters-fa/01-intro.md)
2. [فصل ۲ — دامنه و مدل تهدید](chapters-fa/02-scope-risk-threat-model.md)
3. [فصل ۳ — چشم‌انداز تهدید](chapters-fa/03-threat-landscape.md)
4. [فصل ۶ — مدل کنترل چرخهٔ عمر](chapters-fa/06-pipeline.md)
5. [فصل ۷ — امنیت `LLM` و `RAG`](chapters-fa/07-llm-rag-security.md)
6. [فصل ۱۲ — نگاشت تهدید، کنترل و ابزار](chapters-fa/12-threat-control-tools-map.md)

بعد از این مرور اولیه، با جدول زیر مسیر تخصصی نقش خودتان را ادامه دهید (بدون پیش‌زمینه مستقیم وسط فصل‌های ۷ یا ۱۲ نروید).

---

## مسیرهای مطالعه بر اساس نقش (هر کدام ۵ پیوند)

| نقش | مسیر پیشنهادی |
|------|------|
| **معمار (`Architect`)** | [سطح حمله فصل ۲](chapters-fa/02-scope-risk-threat-model.md#ماتریس-سطح-حمله) ← [تصمیم‌های انتشار فصل ۶](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار) ← [کارت‌های پیوست E.1](chapters-fa/17-appendix-e-implementation-reference.md#e1-کارتهای-معماری-architecture-cards) ← [ماتریس تصمیم E.2](chapters-fa/17-appendix-e-implementation-reference.md#e2-ماتریس-تصمیم-decision-matrix) ← [نگاشت اصلی فصل ۱۲](chapters-fa/12-threat-control-tools-map.md#نگاشت-اصلی) |
| **`AppSec` / امنیت هوش مصنوعی** | [تهدیدهای فصل ۳](chapters-fa/03-threat-landscape.md) ← [شرایط پذیرش `CP 7` فصل ۶](chapters-fa/06-pipeline.md#شرایط-پذیرش-آزمون-نقطه-کنترلی-۷) ← [`LLM/RAG` فصل ۷](chapters-fa/07-llm-rag-security.md) ← [`SOC` فصل ۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [ابزارهای فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| **تیم `ML / MLOps`** | [نقاط کنترل فصل ۶](chapters-fa/06-pipeline.md#نقاط-کنترلی-چرخه-حیات) ← [زنجیرهٔ تأمین فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) ← [داده و حریم خصوصی فصل ۴](chapters-fa/04-data-security-privacy.md) ← [ضدالگوهای فصل ۹](chapters-fa/09-anti-patterns.md) ← [الگوی `Evidence Pack` بخش E.4](chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template) |
| **تیم پلتفرم / `SRE`** | [`Kubernetes` فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [مدل خودمیزبان E.7.3](chapters-fa/17-appendix-e-implementation-reference.md#e73-مثال-c-پلتفرم-مدل-خودمیزبان-vllmkserve-روی-kubernetes) ← [امضا و منشأ فصل ۵](chapters-fa/05-model-artifact-supply-chain.md#منشأ-و-امضا) |
| **`GRC` / انطباق** | [`Evidence Pack` فصل ۱۱](chapters-fa/11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) ← [نقشهٔ راه بلوغ فصل ۱۴](chapters-fa/14-maturity-roadmap.md) ← [واژه‌نامه فصل ۱۵](chapters-fa/15-conclusion-appendix.md#واژهنامه-کوتاه) ← [نگاشت `NIST IR 8596`](chapters-fa/15-conclusion-appendix.md#پیوست-نگاشت-نمایه-سایبری-هوش-مصنوعی-nist-ir-8596) ← [سرویس‌های مدیریت‌شده پیوست D](chapters-fa/15-conclusion-appendix.md#پیوست-d-مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) |

---

## بر اساس هدف

| هدف | مسیر |
|------|------|
| نمای کلی مدیریتی | فصل [۱](chapters-fa/01-intro.md) ← [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۴](chapters-fa/14-maturity-roadmap.md) |
| شناخت تهدیدها | فصل [۳](chapters-fa/03-threat-landscape.md) ← [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۳](chapters-fa/13-case-studies.md) |
| پیاده‌سازی کنترل‌های چرخهٔ عمر | فصل [۶](chapters-fa/06-pipeline.md) ← [۱۲](chapters-fa/12-threat-control-tools-map.md) ← [چک‌لیست‌های فصل ۱۵](chapters-fa/15-conclusion-appendix.md#چکلیست-عملیاتی-محیط-تولید) |
| `LLM` / `RAG` / `Agent` | فصل [۷](chapters-fa/07-llm-rag-security.md) ← [۸](chapters-fa/08-agentic-ai-security.md) ← [۹](chapters-fa/09-anti-patterns.md) · [هم‌ترازی AARM](references/fa/AARM-ALIGNMENT.md) |
| فقط `API` هوش مصنوعی مدیریت‌شده | فصل [۲ — سرویس‌های مدیریت‌شده](chapters-fa/02-scope-risk-threat-model.md#مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) ← [۷](chapters-fa/07-llm-rag-security.md) ← [پیوست D](chapters-fa/15-conclusion-appendix.md#پیوست-d-مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) |
| `Shadow AI` و حاکمیت | فصل [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۱](chapters-fa/11-governance-evidence.md) ← [مطالعهٔ موردی سامسونگ فصل ۱۳](chapters-fa/13-case-studies.md) |
| امنیت `MCP` | فصل [۷ — امنیت `MCP`](chapters-fa/07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) ← [۸](chapters-fa/08-agentic-ai-security.md) ← [۱۲](chapters-fa/12-threat-control-tools-map.md) ← [مورد `MCP` فصل ۱۳](chapters-fa/13-case-studies.md) |
| `SOC` و عملیات | فصل [۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [۱۱](chapters-fa/11-governance-evidence.md) |
| `Kubernetes` | فصل [۱۶](chapters-fa/16-kubernetes-deployment-reference.md) |
| **استقرار در محیط عملیاتی** | **[پیوست E](chapters-fa/17-appendix-e-implementation-reference.md)** ← فصل [۶](chapters-fa/06-pipeline.md) ← فصل [۱۲](chapters-fa/12-threat-control-tools-map.md) |

---

## حداقل خط مبناهای امنیتی (سطوح را با هم مخلوط نکنید)

بر اساس [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار):

1. **سطح ۱ (پایه):** تصمیم‌های مستند در **`CP 4` و `CP 8`**؛ تست امنیتی **`CP 7`** در هر انتشار اجرا و نتیجه‌اش **ثبت** می‌شود (هنوز الزاماً مسدودکننده نیست)؛ شواهد یکپارچگی **`CP 9`** **اجباری** است (امضای مدل **یا** اسنپ‌شات پیکربندی `API` مدیریت‌شده).
2. **سطح ۲ به بالا (محیط عملیاتی):** هر سه نقطهٔ **`CP 4`، `CP 7` و `CP 8`** در تمام چرخه‌های انتشار و بازآموزی (`CT`) **مسدودکننده** هستند (مگر با استثنای رسمی و ثبت‌شده)؛ همچنین **`CP 9`** در نبود شواهد یکپارچگی، **ذخیره‌سازی و استقرار را مسدود می‌کند** — هش تاییدشده در `CP 8` باید هنگام پذیرش (`Admission`) بررسی شود ([فصل ۶](chapters-fa/06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou)).
3. **`Evidence Pack`** برای هر نسخه (الگو و نمونهٔ پرشده: [پیوست E.4](chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template)؛ اسکیمای ماشین‌خوان: [`schemas/`](schemas/fa/README.md)).
4. ارسال تله‌متری زمان اجرا به `SOC` با رعایت حریم خصوصی پرامپت‌ها و پاسخ‌ها (فصل‌های ۱۰ و ۴).
5. انتخاب کارت معماری متناسب با پشتهٔ فناوری شما ([پیوست E.1](chapters-fa/17-appendix-e-implementation-reference.md#e1-کارتهای-معماری-architecture-cards)).

جزئیات سطوح بلوغ: [فصل ۱۴](chapters-fa/14-maturity-roadmap.md).

> **پایپ‌لاین‌ها و ابزارهای مرجع:** نمونه‌های سیاست `Conftest/OPA` در [`policies/`](policies/fa/README.md) (شامل قواعد استقرار `Kubernetes` در [`policies/k8s/`](policies/fa/k8s-README.md))، اسکیمای `JSON` برای `Evidence Pack` در [`schemas/`](schemas/fa/README.md) و اسکنر ایستای `MCP`/مدل به‌همراه اسکریپت‌های بررسی مخزن در [اسکریپت‌های همراه](scripts/README.md) (`scripts/ai_security_scan.py` و `scripts/verify_repo.py`) قرار دارند. این فایل‌ها هدف کنترلی فصل‌های ۵، ۶، ۸، ۱۱، ۱۲ و ۱۶ را به‌شکل عملی نشان می‌دهند — پیش از استفاده در محیط تولید، آن‌ها را متناسب با سازمان خود تنظیم کنید.

---

## قالب‌ها

| قالب | مکان |
|--------|----------|
| Markdown (منبع) | پوشهٔ `chapters-fa/` (فارسی) و `chapters-en/` (انگلیسی) |
| وب‌سایت مستندات | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| وب‌سایت نگه‌دارنده | [mhsec.me](https://mhsec.me) |
| Word (اختیاری) | ساخت محلی: `python scripts/build-docx.py --render-mermaid` |

---

## ارسال بازخورد

برای بهبود این راهنما می‌توانید [یک Issue ثبت کنید](https://github.com/MHaghighian/MLSecOps/issues) یا [یک گفتگوی فنی باز کنید](https://github.com/MHaghighian/MLSecOps/discussions).
