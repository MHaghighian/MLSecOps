# راهنمای شروع سریع

> **زبان‌ها / Languages:** [English (Default)](GETTING-STARTED.md) · **فارسی (Persian)** · [中文 (简体)](GETTING-STARTED.zh.md)

نقاط ورود سریع برای **مدل مرجع و راهنمای عملی MLSecOps**.  
فهرست کامل بخش‌ها: [TABLE-OF-CONTENTS.md](chapters-fa/TABLE-OF-CONTENTS.md).

> **پیش از ورود به فصل‌ها از اینجا شروع کنید.** این مخزن یک **مدل مرجع متن‌باز MLSecOps و معماری کنترل** (همراه با نمونه‌های خوانش‌پذیر ماشین [`schemas/`](schemas/fa/README.md) و [`policies/`](policies/fa/README.md)) را تعریف می‌کند — نه یک محصول تجاری CI/CD آماده‌نصب و نه یک استاندارد دارای گواهی ISO/EU. جدول‌ها، طرح‌واره‌ها و مثال‌های ابزارها را متناسب با پلتفرم خود تطبیق دهید.

---

## اصطلاحات در ۶۰ ثانیه

| اصطلاح | به چه معناست | به چه معنا **نیست** |
|------|--------|-------------------|
| **نقطه کنترل (`CP`) ۱–۱۰** | محل رخداد شواهد یا یک تصمیم در چرخه عمر ([فصل ۶](chapters-fa/06-pipeline.md)) | یک Job اجباری در Jenkins/GitHub Actions |
| **تصمیم‌های انتشار** | **`CP 4, 7, 8`** — تصمیم سیاست‌محور تایید/رد (go/no-go) | امضا کردن / اسنپ‌شات پیکربندی |
| **نقطه بازرسی یکپارچگی** | **`CP 9`** — در صورت نبود امضا/گواهی اصالت/راستی‌آزمایی (یا شواهد پیکربندی API مدیریت‌شده) **ذخیره/استقرار** را مسدود می‌کند | یک «گیت انتشار سیاست‌محور» چهارم از همان جنس ۴/۷/۸ |
| **سطح بلوغ ۱ / ۲ / ۳** | میزان استحکام برنامه امنیتی ([فصل ۱۴](chapters-fa/14-maturity-roadmap.md)) | گواهی‌نامه ISO/EU |
| **`Evidence Pack`** | بسته قابل ممیزی به ازای هر انتشار ([فصل ۱۱](chapters-fa/11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست)) | محصولی که از این مخزن دانلود می‌کنید |
| **`Baseline` (معیارها)** | مدل/معیار مرجع امضاشده برای پایش رگرسیون | مجموعه قواعد الزامی «حداقل خط مبنای امنیتی» (مفهومی متفاوت) |

کارت تصمیم متعارف: [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار).

---

## ابتدا کدام چارچوب؟

| به چه نیاز دارید… | ابتدا این را بخوانید |
|-----------|------------|
| استاندارد رسمی امنیت سایبری هوش مصنوعی (تهدیدها، رخدادهای امنیتی، تعاملات کاهش خطر) | **ISO/IEC 27090:2026** (استاندارد راهنما — بندهای ۵–۷ و پیوست‌های A–C) |
| همراه باز جامعه‌محور تهدید/کنترل | [OWASP AI Exchange](https://owaspai.org) (مشارکت‌کننده باز در ISO/IEC 27090) |
| زمان مسدودسازی انتشار + چه شواهدی نگه‌داری شود | **این راهنما** ([فصل ۶](chapters-fa/06-pipeline.md)، [پیوست E](chapters-fa/17-appendix-e-implementation-reference.md)) |
| برنامه ریسک هوش مصنوعی سازمانی / زبان AIMS / CSF | ISO/IEC 42001 / NIST AI RMF؛ لنز تحلیل شکاف اختیاری: NIST IR 8596 (**پیش‌نویس iprd — گواهی‌نامه نیست**) |
| مثال‌های ابزار (همه را نصب **نکنید**) | [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) — بر اساس برچسب بلوغ انتخاب کنید |

جزئیات ارتباط: [فصل ۱ — ارتباط با ISO/IEC 27090:2026](chapters-fa/01-intro.md#رابطه-با-isoiec-270902026) · [ارتباط با OWASP AI Exchange](chapters-fa/01-intro.md#رابطه-با-owasp-ai-exchange).

---

## شروع سریع (۵ دقیقه)

1. [چرا این راهنما مهم است](chapters-fa/01-intro.md#چرا-این-راهنما-اهمیت-دارد) را بخوانید (فصل ۱)
2. [آنچه این راهنما اضافه می‌کند](chapters-fa/01-intro.md#این-راهنما-چه-چیزی-فراتر-از-isoiec-27090-owasp-openssf-و-nist-اضافه-میکند) را مرور اجمالی کنید (فصل ۱)  
3. [ماتریس سطح حمله](chapters-fa/02-scope-risk-threat-model.md#ماتریس-سطح-حمله) را مرور اجمالی کنید (فصل ۲)  
4. [نقاط کنترل چرخه عمر](chapters-fa/06-pipeline.md#نقاط-کنترلی-چرخه-حیات) + [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار) را بررسی کنید (فصل ۶)  
5. [نگاشت اصلی](chapters-fa/12-threat-control-tools-map.md#نگاشت-اصلی) را باز کنید (فصل ۱۲)  

---

## تازه‌وارد در امنیت هوش مصنوعی هستید؟

ترتیب پیشنهادی مطالعه برای مرور نخست:

1. [فصل ۱ — مقدمه](chapters-fa/01-intro.md)
2. [فصل ۲ — دامنه و مدل تهدید](chapters-fa/02-scope-risk-threat-model.md)
3. [فصل ۳ — چشم‌انداز تهدید](chapters-fa/03-threat-landscape.md)
4. [فصل ۶ — مدل کنترل چرخه عمر](chapters-fa/06-pipeline.md)
5. [فصل ۷ — امنیت LLM و RAG](chapters-fa/07-llm-rag-security.md)
6. [فصل ۱۲ — نگاشت تهدید، کنترل و ابزار](chapters-fa/12-threat-control-tools-map.md)

سپس با استفاده از مسیرهای زیر بر اساس نقش خود ادامه دهید (از پریدن مستقیم به میانه فصل‌های ۷ یا ۱۲ خودداری کنید).

---

## مسیرهای مطالعه بر اساس نقش (هر کدام ۵ پیوند)

| نقش | مسیر |
|------|------|
| **معمار (Architect)** | [سطح حمله فصل ۲](chapters-fa/02-scope-risk-threat-model.md#ماتریس-سطح-حمله) ← [تصمیم‌های انتشار فصل ۶](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار) ← [کارت‌های پیوست E.1](chapters-fa/17-appendix-e-implementation-reference.md#e1-کارتهای-معماری-architecture-cards) ← [ماتریس E.2](chapters-fa/17-appendix-e-implementation-reference.md#e2-ماتریس-تصمیم-decision-matrix) ← [نگاشت اصلی فصل ۱۲](chapters-fa/12-threat-control-tools-map.md#نگاشت-اصلی) |
| **AppSec / امنیت AI** | [تهدیدهای فصل ۳](chapters-fa/03-threat-landscape.md) ← [شرایط پذیرش CP7 فصل ۶](chapters-fa/06-pipeline.md#شرایط-پذیرش-آزمون-نقطه-کنترلی-۷) ← [LLM/RAG فصل ۷](chapters-fa/07-llm-rag-security.md) ← [SOC فصل ۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [ابزارهای فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| **ML / MLOps** | [نقاط کنترل فصل ۶](chapters-fa/06-pipeline.md#نقاط-کنترلی-چرخه-حیات) ← [زنجیره تأمین فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) ← [داده/حریم خصوصی فصل ۴](chapters-fa/04-data-security-privacy.md) ← [ضدالگوهای فصل ۹](chapters-fa/09-anti-patterns.md) ← [`Evidence Pack` بخش E.4](chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template) |
| **پلتفرم / SRE** | [K8s فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [خودمیزبان E.7.3](chapters-fa/17-appendix-e-implementation-reference.md#e73-مثال-c-پلتفرم-مدل-خودمیزبان-vllmkserve-روی-kubernetes) ← [امضای فصل ۵](chapters-fa/05-model-artifact-supply-chain.md#منشأ-و-امضا) |
| **GRC / انطباق** | [`Evidence Pack` فصل ۱۱](chapters-fa/11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) ← [بلوغ فصل ۱۴](chapters-fa/14-maturity-roadmap.md) ← [واژه‌نامه فصل ۱۵](chapters-fa/15-conclusion-appendix.md#واژهنامه-کوتاه) ← [نگاشت Cyber AI Profile](chapters-fa/15-conclusion-appendix.md#پیوست-نگاشت-نمایه-سایبری-هوش-مصنوعی-nist-ir-8596) ← [هوش مصنوعی مدیریت‌شده پیوست D](chapters-fa/15-conclusion-appendix.md#پیوست-d-مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) |

---

## بر اساس هدف

| هدف | مسیر |
|------|------|
| نمای کلی مدیریتی | فصل [۱](chapters-fa/01-intro.md) ← [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۴](chapters-fa/14-maturity-roadmap.md) |
| درک تهدیدها | فصل [۳](chapters-fa/03-threat-landscape.md) ← [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۳](chapters-fa/13-case-studies.md) |
| پیاده‌سازی کنترل‌های چرخه عمر | فصل [۶](chapters-fa/06-pipeline.md) ← [۱۲](chapters-fa/12-threat-control-tools-map.md) ← [چک‌لیست‌های ۱۵](chapters-fa/15-conclusion-appendix.md#چکلیست-عملیاتی-محیط-تولید) |
| LLM / RAG / Agent | فصل [۷](chapters-fa/07-llm-rag-security.md) ← [۸](chapters-fa/08-agentic-ai-security.md) ← [۹](chapters-fa/09-anti-patterns.md) · [هم‌ترازی AARM](references/fa/AARM-ALIGNMENT.md) |
| فقط API هوش مصنوعی مدیریت‌شده | فصل [۲ هوش مصنوعی مدیریت‌شده](chapters-fa/02-scope-risk-threat-model.md#مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) ← [۷](chapters-fa/07-llm-rag-security.md) ← [پیوست D](chapters-fa/15-conclusion-appendix.md#پیوست-d-مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) |
| Shadow AI / حاکمیت | فصل [۲](chapters-fa/02-scope-risk-threat-model.md) ← [۱۱](chapters-fa/11-governance-evidence.md) ← [پرونده سامسونگ ۱۳](chapters-fa/13-case-studies.md) |
| امنیت MCP | فصل [۷ MCP](chapters-fa/07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) ← [۸](chapters-fa/08-agentic-ai-security.md) ← [۱۲](chapters-fa/12-threat-control-tools-map.md) ← [آزمایشگاه MCP ۱۳](chapters-fa/13-case-studies.md) |
| SOC / عملیات | فصل [۱۰](chapters-fa/10-monitoring-soc-ir.md) ← [۱۱](chapters-fa/11-governance-evidence.md) |
| Kubernetes | فصل [۱۶](chapters-fa/16-kubernetes-deployment-reference.md) |
| **استقرار عملیاتی** | **[پیوست E](chapters-fa/17-appendix-e-implementation-reference.md)** ← فصل [۶](chapters-fa/06-pipeline.md) ← فصل [۱۲](chapters-fa/12-threat-control-tools-map.md) |

---

## حداقل خط مبناهای امنیتی (سطوح را با هم مخلوط نکنید)

برگرفته از [مدل تصمیم انتشار](chapters-fa/06-pipeline.md#مدل-تصمیمگیری-انتشار):

1. **سطح ۱ (بنیادین):** تصمیم‌های مستندشده در **`CP 4` و `8`**؛ **`CP 7`** در هر انتشار اجرا و **ثبت** می‌شود (هنوز الزام به مسدودسازی ندارد)؛ شواهد یکپارچگی **`CP 9`** **اجباری** است (امضا **یا** اسنپ‌شات پیکربندی API مدیریت‌شده).  
2. **سطح ۲ به بالا / عملیاتی:** **`CP 4, 7, 8`** در هر چرخه انتشار/CT **مسدودکننده** هستند (مگر با یک استثنای رسمی و ممیزی‌شده)؛ **`CP 9`** همچنان در نبود شواهد یکپارچگی **ذخیره/استقرار را مسدود می‌کند** — دایجست تاییدشده در `CP 8` را در مرحله **پذیرش (Admission)** مقید کنید ([فصل ۶](chapters-fa/06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou)).  
3. **`Evidence Pack`** به ازای هر انتشار (الگو + نمونه تکمیل‌شده: [پیوست E.4](chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template)؛ طرح‌واره خوانش‌پذیر ماشین: [`schemas/`](schemas/fa/README.md)).  
4. ارسال تله‌متری زمان اجرا به SOC همراه با مدیریت آگاهانه از حریم خصوصی برای پرامپت/پاسخ (فصل‌های ۱۰ و ۴).  
5. کارت معماری منطبق با پشته فناوری شما ([پیوست E.1](chapters-fa/17-appendix-e-implementation-reference.md#e1-کارتهای-معماری-architecture-cards)).  

جزئیات بلوغ: [فصل ۱۴](chapters-fa/14-maturity-roadmap.md).

> **پایپ‌لاین‌ها و ابزارهای مرجع:** نمونه‌های مرجع Conftest/OPA در [`policies/`](policies/fa/README.md) (شامل قواعد بار کاری Kubernetes در [`policies/k8s/`](policies/fa/k8s-README.md))، طرح‌واره JSON بسته شواهد در [`schemas/`](schemas/fa/README.md)، و اسکن ایستا و سریع MCP/مدل و بررسی‌های مخزن در [اسکریپت‌های همراه](scripts/README.md) (`scripts/ai_security_scan.py`، `scripts/verify_repo.py`) قرار دارند. این موارد نیت کنترلی فصل‌های ۵، ۶، ۸، ۱۱، ۱۲ و ۱۶ را نشان می‌دهند — پیش از استفاده در محیط تولید متناسب‌سازی کنید.

---

## قالب‌ها

| قالب | مکان |
|--------|----------|
| Markdown (منبع) | `chapters-en/*.md` در این مخزن |
| وب‌سایت مستندات | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| وب‌سایت نگه‌دارنده | [mhsec.me](https://mhsec.me) |
| Word (اختیاری) | ساخت محلی: `python scripts/build-docx.py --render-mermaid` |

---

## ارسال بازخورد

به بهبود این راهنما کمک کنید: [ثبت یک Issue](https://github.com/MHaghighian/MLSecOps/issues) یا [آغاز یک گفتگو](https://github.com/MHaghighian/MLSecOps/discussions).
