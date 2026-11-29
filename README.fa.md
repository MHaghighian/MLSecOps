# مدل مرجع و راهنمای عملی MLSecOps

> **زبان‌ها / Languages:** [English (Default)](README.md) · **فارسی (Persian)** · [中文 (简体)](README.zh.md)

> **مدل مرجع و راهنمای عملی متن‌باز MLSecOps برای امنیت هوش مصنوعی، LLM/RAG، هوش مصنوعی عاملی (Agentic AI) و MLOps امن.**

[![Status](https://img.shields.io/badge/status-stable-blue)](i18n/fa/CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.0-lightgrey)](i18n/fa/CHANGELOG.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-mhaghighian.github.io%2FMLSecOps-blue)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-green.svg)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**مدل مرجع و راهنمای عملی MLSecOps** یک مدل مرجع و کتابچه راهنمای مهندسی متن‌باز برای **امنیت هوش مصنوعی**، **امنیت یادگیری ماشین** و **MLOps امن** در سراسر چرخه عمر کامل یادگیری ماشین — از داده و آموزش تا استقرار، پایش زمان اجرا، SOC و حاکمیت — است.

این پروژه یک **مدل کنترل چرخه عمر عملیاتی (`CP 1–10`)**، **طرح‌واره JSON خوانش‌پذیر ماشین برای `Evidence Pack`**، نمونه‌های **Policy-as-Code مبتنی بر OPA/Conftest** برای پذیرش (Admission)، و طرح‌های معماری **Secure-by-Design** را تعریف می‌کند که **امنیت LLM**، **امنیت RAG**، **هوش مصنوعی عاملی**، **MCP**، **امنیت زنجیره تأمین هوش مصنوعی** و الگوهای **DevSecOps** برای سامانه‌های هوش مصنوعی عملیاتی را پوشش می‌دهند. این یک مدل مرجع و راهنمای متن‌باز مستقل است — نه دفترچه راهنمای یک محصول و نه یک استاندارد رسمی OWASP، NIST یا ISO.

**تازه‌وارد هستید؟** با [راهنمای شروع سریع](GETTING-STARTED.fa.md) (اصطلاحات + مسیرهای نقش‌محور) آغاز کنید. مستقیماً به میانه فصل‌های ۷ یا ۱۲ نپرید.

| | |
|---|---|
| **مطالعه آنلاین (توصیه‌شده)** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **مخزن کد منبع** | [github.com/MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) |
| **نویسندگان** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) |
| **وب‌سایت نگه‌دارنده** | [mhsec.me](https://mhsec.me) |
| **آخرین انتشار** | [v2.0.0](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.0) |
| **استناد (DOI)** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) |
| **OpenSSF** | [Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## این راهنما برای چه کسانی است؟

مهندسان امنیت، تیم‌های ML/MLOps، معماران و مالکان ریسک که به یک مرجع **عملی MLSecOps** نیاز دارند که در درجه اول با **ISO/IEC 27090:2026** هم‌تراز باشد و در کنار آن MITRE ATLAS، NIST AI RMF / IR 8596، ISO/IEC 42001، OpenSSF Secure MLOps، CSA MAESTRO و OWASP را با کنترل‌های عملیاتی، شواهد و راهنمای استقرار تدریجی در بر بگیرد.

---

## این راهنما چه چیزی اضافه می‌کند

این پروژه یک **معماری مرجع و مدل کنترل MLSecOps** مستقل را تعریف می‌کند که با **ISO/IEC 27090:2026**، ISO/IEC 42001، MITRE ATLAS، NIST AI RMF / IR 8596، OpenSSF Secure MLOps، CSA MAESTRO و OWASP نگاشت متقابل شده است. دستاوردهای عملیاتی اصلی آن عبارت‌اند از:

1. **ده نقطه کنترل چرخه عمر (`CP 1–10`)** — یک رشته کنترل پیوسته از آغاز تغییر تا زمان اجرا و SOC  
2. **تصمیم‌های مسدودکننده انتشار** در نقاط کنترل **۴، ۷ و ۸** (مسدودسازی در `CP 7` در سطح ۲ به بالا) — و به‌صورت جداگانه، یک **نقطه بازرسی یکپارچگی/اصالت اجباری در `CP 9`** که هنگام پذیرش (Admission) به دایجستِ تاییدشده در `CP 8` مقید می‌شود تا شکاف TOCTOU را ببندد  
3. **`Evidence Pack` قابل ممیزی** به ازای هر انتشار — همراه با طرح‌واره JSON خوانش‌پذیر ماشین ([`schemas/`](schemas/fa/README.md))، نمونه‌های سیاست پذیرش OPA/Conftest و بارهای کاری Kubernetes ([`policies/`](policies/fa/README.md)) و ابزارهای همراه اسکنر ایستا/تضمین کیفیت ([`scripts/`](scripts/README.md) · `tests/`)  
4. **[مرجع پیاده‌سازی](chapters-fa/17-appendix-e-implementation-reference.md)** — کارت‌های معماری، ماتریس تصمیم، الگوها، کتابچه‌های عملیات (Playbook) و طرح‌های جامع سرتاسری **Secure-by-Design** (`E.7`)

بیشتر بدانید: [فصل ۱ — آنچه این راهنما فراتر از ISO/IEC 27090، OWASP، OpenSSF و NIST اضافه می‌کند](chapters-fa/01-intro.md#این-راهنما-چه-چیزی-فراتر-از-isoiec-27090-owasp-openssf-و-nist-اضافه-میکند). همچنین [راهنمای شروع سریع](GETTING-STARTED.fa.md) را ببینید.

---

## مقایسه با ISO/IEC 27090:2026، OWASP، OpenSSF، NIST، CSA و Google SAIF

این مخزن قرار **نیست** جایگزین استانداردهای بین‌المللی یا ابزارهای امنیتی تجاری شود. هر جا که تهدیدها و راهکارهای امنیت سایبری هوش مصنوعی بین استانداردهای بین‌المللی و دسته‌بندی‌های جامعه هم‌پوشانی دارند، این راهنما **`ISO/IEC 27090:2026`** را به‌عنوان **مبنای استاندارد اصلی** استناد می‌کند (و `OWASP AI Exchange` — که محتوای باز به ISO/IEC 27090 ارائه کرده است — و فهرست‌های موضوعی را به‌عنوان همراهان پیاده‌سازی باز در نظر می‌گیرد). در ادامه، مقایسه‌ای شفاف آورده شده که نشان می‌دهد این مدل مرجع در کجا عمق عملیاتی می‌افزاید و استانداردهای بیرونی در کجا پیشرو هستند.

| چارچوب / استاندارد | نقطه قوت اصلی آن | آنچه این پروژه از نظر عملیاتی اضافه می‌کند | حوزه‌ای که چارچوب بیرونی پیشرو است |
|---|---|---|---|
| **ISO/IEC 27090:2026** *(استاندارد اصلی امنیت هوش مصنوعی)* | استاندارد راهنمای منتشرشده ISO/IEC JTC 1/SC 27 که به رخدادهای امنیتی خاص هوش مصنوعی (`Clause 6.2–6.11`: مسموم‌سازی داده/مستقیم، گریز، استنتاج عضویت، نشت داده، وارونه‌سازی، خروجی حساس، تزریق پرامپت/خروجی، اصالت هوش مصنوعی)، بده‌بستان‌های کاهش خطر (`Clause 7`) و پیوست‌های چرخه عمر/فدرال (`Annex A–C`) می‌پردازد | بندهای `5–7` و پیوست‌های `Annexes A–C` را نگاشت کرده و کنترل‌های کلیدی را به گیت‌های اجرایی انتشار (`CP 4, 7, 8`) تبدیل می‌کند، تایید `CP 8` را به پذیرش `CP 9` مقید می‌سازد، قواعد `Managed-API`، `Pretraining-Distributed` (`E.1.8`)، `KV Cache` و `MCP09` را مشخص می‌کند و انطباق `MLS-*` + طرح‌واره‌های JSON برای `in-toto` v1 / DSSE + نمونه‌های Rego را ارائه می‌دهد | مرجعیت رسمی اجماع بین‌المللی ISO/IEC برای پشتیبانی از رسیدگی ریسک `ISO/IEC 27001`/`42001` و هم‌ترازی مقرراتی (مانند ماده ۱۵ قانون هوش مصنوعی اتحادیه اروپا) |
| **OWASP AI Exchange و LLM / Agentic / MCP Top 10** | دانشنامه متن‌باز (CC0/FLOSS) تهدید/کنترل (مشارکت‌کننده اصلی در ISO/IEC 27090)، رتبه‌بندی ریسک (`LLM01–10`، `MCP01–10`، `ASI`) و راهنمای آزمون روزمره | فهرست‌های باز تهدید را به گیت‌های انتشار CI (`CP 4, 7, 8 ↔ CP 9`) متصل می‌کند و JSON قابل اجرای `Evidence Pack` + قواعد Rego برای Conftest را ارائه می‌دهد | دانشنامه باز گسترده جامعه، چک‌لیست‌های تخصصی `MCP01–10` / `ASI` و به‌روزرسانی‌های سریع جامعه |
| **OWASP AISVS (`v1.01` و `1.02-dev`)** | حوزه‌های راستی‌آزمایی دقیق (`C1–C12` + `Appendix C`) و نیازمندی‌های جزئی L1–L3 برای آزمون امنیت برنامه‌های هوش مصنوعی و عامل‌های کدنویسی | تمام دوازده حوزه `AISVS` (`C1–C12`) به‌همراه `Appendix C`، کنترل‌های انطباق `MLS-*` سطوح L1–L3 (`C3.2.2`، `C3.5.2`، `C8.1.2`، `C8.2.2`، `C9.3.10–14`، `C9.5.8`، `C10.4.13–22`) و بررسی‌های ایستای طرح‌واره (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`) را مستقیماً به پذیرش CI/استقرار (`CP 4/7/8 ↔ CP 9`) با قواعد Rego و بنچمارک‌های کنترل‌شده نگاشت می‌کند ([هم‌ترازی با استانداردها](references/fa/STANDARDS-ALIGNMENT.md)) | گستردگی مشخصات راستی‌آزمایی بالادستی OWASP در میان صدها مورد آزمون جزئی L1–L3 |
| **OWASP MLSVS و LLMSVS** *(پروژه‌های راستی‌آزمایی اینکیوبیتور)* | منشورهای اختصاصی راستی‌آزمایی OWASP برای یادگیری ماشین کلاسیک (`MLSVS`، منشور اینکیوبیتور `2023` برای سنجش اعتماد و تدارکات ML) و برنامه‌های LLM (`LLMSVS`) | کنترل‌های فعال، نگه‌داری‌شده و قابل اجرا را در تمام چرخه عمر ML/LLM/عامل‌محور/پیش‌آموزش ارائه می‌دهد (طرح‌واره‌های JSON انطباق `MLS-*` سطوح L1–L3، گیت‌های OPA/Conftest، `in-toto` v1 / DSSE و `ai_security_scan.py`) در جایی که `MLSVS` در حال حاضر تنها یک منشور پروژه است تا طرح‌واره یا گیت سیاستی اجرایی | جایگاه رسمی برند پروژه‌های بنیاد OWASP برای قالب‌بندی پرسش‌نامه‌های تدارکات در سبک ASVS در کنار `AISVS` |
| **OpenSSF *Visualizing Secure MLOps* (2025)** | نقشه معتبر چرخه عمر ۹ مرحله‌ای MLOps و ماتریس تهدید/کنترل متکی بر ابزارهای زنجیره تأمین `Sigstore`/`SLSA` | تصمیم‌های مسدودکننده انتشار (`CP 4/7/8`) را از نقاط بازرسی یکپارچگی (`CP 9`) جدا می‌کند، `in-toto` Statement v1 + پوشش `DSSE`، سیاست‌های گام `Witness` و الگوهای گراف `Archivista`، اسنپ‌شات‌های `Managed-API`، ایزوله‌سازی `KV Cache` در LLM، `MCP09`، `Pretraining-Distributed` (`E.1.8`) و فیکسچرهای Conftest را اضافه می‌کند | حاکمیت Linux Foundation، یکپارچگی عمیق اکوسیستم `SLSA`/`Sigstore` و پشتیبانی چندفروشنده‌ای |
| **CSA MAESTRO و AARM** | مدل‌سازی تهدید اختصاصی ۷ لایه برای سیستم‌های عاملی (`MAESTRO` `L1–L7`) و مشخصات مجوزدهی کنش در زمان اجرا (`AARM` `R1–R9`) | تمام ۷ لایه `MAESTRO` (`L1–L7`) و `AARM` `R1–R9` ([AARM](references/fa/AARM-ALIGNMENT.md) · [استانداردها](references/fa/STANDARDS-ALIGNMENT.md)) را در یک چرخه عمر کامل داده تا SOC (`CP 1–10`) با اعمال Rego نگاشت متقابل می‌کند | روش‌شناسی عمیق مدل‌سازی تهدید چندعاملی و مشخصات اختصاصی اعمال در زمان اجرا (`aarm.dev`) |
| **Google SAIF** | چارچوب اجرایی ۶ ستونی موجز برای ایمن‌سازی هوش مصنوعی در پلتفرم‌های سازمانی | اصول را به نقاط کنترل دقیق پایپ‌لاین، قواعد سرویس‌دهی Kubernetes ([`policies/k8s/`](policies/fa/k8s-README.md))، کتابچه‌های عملیات SOC (`E.5`) و طرح‌واره‌های `Evidence Pack` ترجمه می‌کند | شفافیت راهبردی/ابری در سطح مدیران با پشتوانه تجربه‌های عملیاتی ابرمقیاس |
| **MITRE ATLAS** | ماتریس معتبر TTP خصمانه (`AML.T*`) و مطالعات موردی رخدادهای واقعی هوش مصنوعی | تکنیک‌های ATLAS را مستقیماً به گیت‌های CI، کشف‌های SIEM (فصل ۱۰)، کنترل‌های انطباق `MLS-*` و آستانه‌های انتشار (فصل ۶/۱۲) نگاشت می‌کند | پایگاه داده مرجع تکنیک‌های مهاجم و گردآوری CTI رخدادها |
| **NIST AI RMF / IR 8596 و ISO/IEC 42001 / 23894** | حاکمیت ریسک سازمانی (`AI RMF`)، هم‌ترازی با CSF 2.0 (`IR 8596`) و سامانه‌های مدیریت هوش مصنوعی قابل ممیزی (`42001`) | بندهای `ISO 42001 Clauses 4–10` و کارکردهای `NIST AI RMF` را مستقیماً به کنترل‌های فنی `CP 1–10`، تله‌متری SOC و رسیدهای `Evidence Pack` در قالب `in-toto` v1 / `DSSE` متصل می‌کند ([هم‌ترازی با استانداردها](references/fa/STANDARDS-ALIGNMENT.md)) | انطباق مقرراتی، دامنه حقوقی (مانند قانون هوش مصنوعی اتحادیه اروپا)، ریسک‌های غیرامنیتی هوش مصنوعی (عدالت، آسیب اجتماعی) و گواهی‌دهی رسمی |

### نقاط قوت صادقانه و محدودیت‌های فعلی

**این مدل مرجع در کجا بیشترین قدرت را دارد:**
- **مکانیک گیت عملیاتی (`CP 4 / 7 / 8 ↔ CP 9`):** راستی‌آزمایی امنیتی و پذیرش استقرار مقید به دایجست را به‌عنوان قراردادهای قابل اعمال CI/CD در نظر می‌گیرد، نه چک‌لیست‌های متنی.
- **آرتیفکت‌های همراه اجرایی و انطباق:** طرح‌واره‌های کارآمد Draft 2020-12 در [`schemas/`](schemas/fa/README.md) را با `https://in-toto.io/Statement/v1` متعارف + پوشش **DSSE** (`--emit-intoto` / `--emit-dsse`)، الگوهای گراف اصالت **Witness** (`in-toto/witness`) و **Archivista** ([راهنمای in-toto / Witness / Archivista](references/fa/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/fa/witness-README.md))، پروفایل انطباق رسمی `MLS-*` (`Levels 1–3`)، سیاست‌های آزمایش‌شده OPA/Conftest در [`policies/`](policies/fa/README.md) (بسته شواهد + بارهای کاری استنتاج Kubernetes) و یک اسکنر نمونه هدر/MCP بدون وابستگی ([`scripts/ai_security_scan.py`](scripts/README.md)) که با یک بنچمارک کنترل‌شده ([`references/EVALUATION-BENCHMARK.md`](references/fa/EVALUATION-BENCHMARK.md)) راستی‌آزمایی شده است، ارائه می‌دهد.
- **گستردگی مدرن در تمام چرخه عمر:** علاوه بر یادگیری ماشین کلاسیک، `Managed-API`، `Pretraining-Distributed` (کلاسترهای `DDP`/`FSDP`/`RLHF`/`DPO` در `E.1.8`)، مدل‌های خودمیزبان، ایزوله‌سازی `KV Cache` (`PromptPeek`/`KV-Cloak`/`VReparo`)، ابطال پشتیبان‌های پایگاه داده برداری (Vector DB)، Docker Model Runner (`E.1.7`) و سنجاق‌کردن ضد Rug-pull برای `MCP09` را پوشش می‌دهد.

**محدودیت‌ها و شکاف‌های شناخته‌شده (به‌صورت شفاف و طراحی‌شده):**
1. **پروژه متن‌باز تک‌نگه‌دارنده:** یک کار مستقل جامعه‌محور است، نه متکی بر اجماع نهادهای استانداردگذار و نه قابل استفاده به‌عنوان ادعای گواهی‌نامه رسمی ISO/OWASP.
2. **بنچمارک کنترل‌شده در برابر تله‌متری میدانی طولی:** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) و بررسی‌های واحد/منفی (`scripts/verify_repo.py`) نرخ یادآوری اسکنر، نبود مثبت کاذب در موارد مرزی گنجانده‌شده و دقت سیاست‌ها را به‌صورت قطعی روی فیکسچرهای ساخته‌شده در کلاس CVE راستی‌آزمایی می‌کنند (`12/12` recall، `0/6` FPR، `7/7` policy fixtures) — و **نه** تله‌متری چندسازمانی و طولی کاهش رخداد در محیط تولید. بررسی‌های نمونه توکار مکمل ابزارهای اختصاصی محیط تولید (`ModelScan`، `Garak`، `Promptfoo`، `Kyverno`، `Gitleaks`) هستند و هرگز جایگزین آن‌ها نمی‌شوند.
3. **متن دارای حق نشر استانداردها و نگاشت‌های مرزی صرفاً مفهومی:** [هم‌ترازی با استانداردها](references/fa/STANDARDS-ALIGNMENT.md) و [فصل ۱۵](chapters-fa/15-conclusion-appendix.md#پیوست-ارجاع-متقابل-بندهای-isoiec-270902026) استانداردهای **ISO/IEC 27090:2026**، **ISO/IEC 42001**، **OWASP AISVS (`C1–C12`)**، **CSA MAESTRO (`L1–L7`)**، **NIST IR 8596** و **MITRE ATLAS** را بر اساس موضوع بند و نیازمندی نگاشت متقابل می‌کنند؛ متن عینی بندهای ISO/IEC به دلیل حق نشر هرگز بازتولید نمی‌شود و Google SAIF / NIST AI 600-1 در حد پل‌های موضوعی سطح بالا باقی می‌مانند.
4. **ساخت تراشه سخت‌افزاری ابرمقیاس خارج از دامنه:** در حالی که `E.1.8` امنیت کلاستر GPU چندگرهی خودمدیریت‌شده (ایزوله‌سازی `NCCL`/RoCE، گواهی‌دهی کارگرها، امضای چک‌پوینت و گیت‌های اعتبارسنجی SFT-to-DPO) را پوشش می‌دهد، ساخت سخت‌افزار سیلیکون سفارشی زیربنایی در مرز مسئولیت مشترک ارائه‌دهنده ابر باقی می‌ماند.

---

## موضوعات پوشش‌داده‌شده

| حوزه | فصل‌ها / تمرکز |
|------|------------------|
| **MLSecOps و مدل‌سازی تهدید** | دامنه، ریسک، تهدیدهای هوش مصنوعی خودگردان |
| **امنیت داده و حریم خصوصی** | داده‌های آموزش، PII، محرمانگی افزونه‌سازی |
| **زنجیره تأمین AI / ML** | آرتیفکت‌های مدل، اصالت (Provenance)، امضا |
| **چرخه عمر امن ML** | ده نقطه کنترل، تصمیم‌های انتشاری که می‌توانید در CI/CD پیاده‌سازی کنید، `Evidence Pack` |
| **امنیت LLM و RAG** | دروازه (Gateway)، گاردریل‌ها، تزریق پرامپت، ACL بازیابی |
| **هوش مصنوعی عاملی و MCP** | سیاست ابزار، گیت نیت (Intent Gate)، اجرای محدودشده |
| **زمان اجرا و SOC** | پایش، کشف، پاسخ به رخداد |
| **حاکمیت و انطباق** | شواهد، نقشه راه بلوغ، الگوهای Kubernetes |

---

## چرا MLSecOps؟

DevSecOps سنتی به‌طور کامل به آرتیفکت‌های مدل، داده‌های آموزش، LLMها، RAG، عامل‌ها یا ریسک‌های زمان اجرای هوش مصنوعی نمی‌پردازد.

**MLSecOps** رویه‌های امنیتی موجود را با کنترل‌های ویژه چرخه عمر، تولید شواهد و حاکمیت متمرکز بر هوش مصنوعی گسترش می‌دهد — بدون آنکه جایگزین پلتفرم CI/CD یا MLOps شما شود.

---

## ویژگی‌های کلیدی

- **مدل کنترل چرخه عمر** ده-نقطه‌ای و نقاط تصمیم انتشار (`CP 8` مقید به `CP 9` در زمان پذیرش)  
- روش‌شناسی **`Evidence Pack`** به ازای هر انتشار — همراه با [`schemas/`](schemas/) خوانش‌پذیر ماشین و نمونه‌های OPA در [`policies/`](policies/)  
- **[مرجع پیاده‌سازی](chapters-fa/17-appendix-e-implementation-reference.md)** — کارت‌های معماری، الگوها، کتابچه‌های عملیات  
- **نگاشت تهدید / کنترل / ابزار** ([فصل ۱۲](chapters-fa/12-threat-control-tools-map.md))  
- امنیت **LLM، RAG، عامل (Agent) و MCP** ([فصل ۷](chapters-fa/07-llm-rag-security.md) · [فصل ۸](chapters-fa/08-agentic-ai-security.md))  
- **زنجیره تأمین هوش مصنوعی** و امنیت آرتیفکت مدل ([فصل ۵](chapters-fa/05-model-artifact-supply-chain.md))  
- الگوهای مرجع **Kubernetes** ([فصل ۱۶](chapters-fa/16-kubernetes-deployment-reference.md))  
- یکپارچگی با SOC، حاکمیت، مطالعات موردی و نقشه راه بلوغ  

---

## شروع سریع

| | |
|---|---|
| **مطالعه آنلاین** | [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/) — راهنمای کامل، جستجو، فهرست مطالب |
| **Markdown** | [فهرست مطالب](chapters-fa/TABLE-OF-CONTENTS.md) · [فصل ۱](chapters-fa/01-intro.md) |
| **مسیرهای نقش‌محور** | [GETTING-STARTED.fa.md](GETTING-STARTED.fa.md) |
| **مشارکت** | [CONTRIBUTING.md](CONTRIBUTING.md) · [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) |

| نقش | از اینجا شروع کنید |
|------|------------|
| مدیر اجرایی / ریسک | [فصل ۱](chapters-fa/01-intro.md) ← [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۱۴](chapters-fa/14-maturity-roadmap.md) |
| مهندس امنیت | [فصل ۲](chapters-fa/02-scope-risk-threat-model.md) ← [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۱۲](chapters-fa/12-threat-control-tools-map.md) |
| ML / MLOps | [فصل ۶](chapters-fa/06-pipeline.md) ← [فصل ۵](chapters-fa/05-model-artifact-supply-chain.md) |
| LLM / RAG / Agent | [فصل ۷](chapters-fa/07-llm-rag-security.md) ← [فصل ۸](chapters-fa/08-agentic-ai-security.md) |
| استقرار عملیاتی | [پیوست E](chapters-fa/17-appendix-e-implementation-reference.md) ← [فصل ۶](chapters-fa/06-pipeline.md) |

وضعیت پروژه، نقشه راه و حاکمیت: [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [CHANGELOG.md](CHANGELOG.md) · [DCO.md](DCO.md).

---

## معماری

چرخه عمر مدیریتی (جزئیات در [فصل ۶](chapters-fa/06-pipeline.md)):

![مدل کنترل چرخه عمر MLSecOps — ده نقطه کنترل از آغاز تغییر تا پایش و تصمیم‌های انتشار](assets/diagrams/01-intro_02.png)

**پوشش:** ML کلاسیک · LLM · RAG · APIهای هوش مصنوعی مدیریت‌شده · عامل‌ها · MCP · Shadow AI · زنجیره تأمین · زمان اجرا · SOC · حاکمیت · الگوهای Kubernetes.

---

## دریافت‌ها

**آخرین انتشار:** **v2.0.0** · [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780)

| قالب | پیوند |
|--------|------|
| **وب‌سایت مستندات** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **Markdown** | `chapters-en/` در این مخزن |
| **کد منبع (ZIP)** | [آرشیو v2.0.0](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |

تمامی انتشارها: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases). فایل‌های ازپیش‌ساخته‌شده **DOCX** (و **PDF** در صورت موفقیت تبدیل) به‌علاوه `HANDBOOK-SHA256SUMS.txt` به‌صورت خودکار در تگ‌های جدید `v*.*.*` از طریق [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml) پیوست می‌شوند؛ برای انتشارهای تاریخی (`v1.1.1`–`v1.3.0`) یا ساخت‌های سفارشی، نسخه Word را به‌صورت محلی بسازید (زیر).

### ساخت DOCX توسط خودتان

نسخه چاپی Word را از منابع Markdown تولید کنید:

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

**خروجی:** `dist/MLSecOps-Reference-Model-v{version}.docx` (نسخه از [CITATION.cff](CITATION.cff) خوانده می‌شود). در صورت نیاز از Word (یا Pandoc) خروجی PDF بگیرید.

| گزینه | کاربرد |
|--------|---------|
| `--render-mermaid` | رندر کردن PNGهای جاافتاده نمودار از `assets/diagrams/source/*.mmd` (با استفاده از Chrome یا Edge سیستم) |
| `--reference path/to/file.docx` | جایگزینی الگوی سبک Word |
| `--output path/to/file.docx` | مسیر خروجی سفارشی |
| `--skip-validate` | رد کردن بررسی‌های محتوای پس از ساخت |

ساخت از **Pandoc** با الگوی Word پروژه (`scripts/templates/reference.docx` یا دانلود خودکار از [DOCX انتشار v1.0.0](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) در اولین اجرا) استفاده می‌کند. جزئیات الگو: [scripts/templates/README.md](scripts/templates/README.md). چک‌لیست نگه‌دارنده: [RELEASING.md](RELEASING.md).

### بررسی محلی طرح‌واره‌ها، سیاست‌ها و کنترل‌های ایستا

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

برای شناسه‌های قاعده (`MCP-*` / `MODEL-*`) به [scripts/README.md](scripts/README.md) و برای نحوه استفاده از سیاست پذیرش به [policies/README.md](policies/fa/README.md) مراجعه کنید.

---

## پرسش‌های متداول

| پرسش | پاسخ |
|----------|--------|
| **MLSecOps چیست؟** | رویه‌های امنیتی برای چرخه عمر ML/AI — گسترش DevSecOps با کنترل‌های مدل، داده، LLM، RAG، عامل و زمان اجرا. |
| **آیا این یک سند رسمی OWASP یا NIST است؟** | خیر. به آن چارچوب‌ها ارجاع می‌دهد اما یک راهنمای متن‌باز مستقل است (CC BY-SA 4.0). |
| **مطالعه را از کجا شروع کنم؟** | [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/) یا [فصل ۱](chapters-fa/01-intro.md). |
| **چگونه به این اثر استناد کنم؟** | از [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) یا [CITATION.cff](CITATION.cff) استفاده کنید. |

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

از بررسی متخصصان و فعالان این حوزه استقبال می‌کنیم.

- **اشکال یا خطای تایپی:** [ثبت یک Issue](https://github.com/MHaghighian/MLSecOps/issues)  
- **پیشنهاد / گفتگو:** [GitHub Discussions](https://github.com/MHaghighian/MLSecOps/discussions)  
- **Pull request:** [CONTRIBUTING.md](CONTRIBUTING.md) را ببینید  

اگر راهنما را بررسی کنید و مایل به درج نامتان باشید، می‌توانیم نام شما را در بخش **بازبین‌های جامعه (Community reviewers)** اضافه کنیم (صرفاً با اجازه شما).

**این پروژه را به اشتراک بگذارید:** پیوند دادن از لینکدین، پست‌های وبلاگ، رشته‌های گفتگوی جامعه OWASP، Dev.to یا ویکی‌های امنیتی داخلی به دیگران کمک می‌کند پروژه را پیدا کنند و دیده شدن جستجو برای `MLSecOps`، `MLSecOps Reference Model` و `MLSecOps Practical Reference Guide` را بهبود می‌بخشد.

---

## استناد به این اثر

برای فراداده خوانش‌پذیر ماشین به [CITATION.cff](CITATION.cff) مراجعه کنید.

**نویسندگان:** [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.0).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```

---

## چارچوب‌های ارجاع‌شده

- **ISO/IEC 27090:2026** (*Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*، استاندارد اصلی امنیت هوش مصنوعی)  
- ISO/IEC 42001 · ISO/IEC 23894 · ISO/IEC 27001 / 27002  
- MITRE ATLAS  
- NIST AI RMF · NIST Cyber AI Profile (IR 8596 iprd)  
- OpenSSF MLSecOps Whitepaper (2025)  
- CSA MAESTRO & CSA AARM — [هم‌ترازی AARM](references/fa/AARM-ALIGNMENT.md) (زمان اجرای عاملی؛ نگاشت تکمیلی)  
- OWASP AI Exchange (https://owaspai.org/ — همراه باز جامعه و مشارکت‌کننده در ISO/IEC 27090) · OWASP LLM Top 10 (2025) · OWASP Agentic / MCP · OWASP ML Top 10 (پیش‌نویس)  
- EU AI Act

---

## مشارکت · مجوز

| | |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | نحوه مشارکت |
| [LICENSE](LICENSE) | CC BY-SA 4.0 |
| [SECURITY.md](SECURITY.md) | گزارش مسائل امنیتی در این مخزن |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | استانداردهای جامعه |

پرسش‌ها: [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions).
