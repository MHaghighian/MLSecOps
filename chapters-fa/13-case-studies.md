# فصل ۱۳: مطالعات موردی و درس‌آموخته‌ها

## هدف فصل

مطالعات موردی نشان می‌دهند که ریسک‌های `MLSecOps` صرفاً نظری نیستند. بسیاری از رخدادها از ترکیب داده، مدل، زنجیره تأمین، دسترسی و زمان اجرا (runtime) ناشی می‌شوند.

> **منابع:** ارجاعات اصلی هر مورد به‌صورت درون‌خطی در ادامه و در پیوست [ادعاها و شواهد](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵) آمده است.

**راهنما:** **رخداد مستندشده** = `CVE` منتشرشده، پژوهش ارائه‌شده از سوی فروشنده، یا گزارش به‌طور گسترده استنادشده همراه با منبع اصلی. **الگوی توصیفی (Illustrative pattern)** = ضدالگوی طراحی برای مدل‌سازی تهدید، نه یک `CVE` منفرد از یک فروشنده.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- مطالعات موردی MITRE ATLAS: https://atlas.mitre.org/
- پایگاه داده رخدادهای هوش مصنوعی (AI Incident Database): https://incidentdatabase.ai/ (OWASP AI Exchange: https://owaspai.org/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [پیوست ادعاها و شواهد](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)
- [نقشه تهدید-کنترل](12-threat-control-tools-map.md) (فصل ۱۲)

## آسیب‌پذیری LeftoverLocals (CVE-2023-4969) — **رخداد مستندشده**

شرکت `Trail of Bits` در ژانویه ۲۰۲۴ آسیب‌پذیری `LeftoverLocals` را گزارش کرد: داده‌های باقی‌مانده از پاسخ‌های LLM در حافظه GPU میان فرایندها قابل خواندن بود که به نشت داده میان برنامه‌ها منجر می‌شد (در پردازنده‌های گرافیکی Apple، Qualcomm، AMD و Imagination).

**مرجع:** [Trail of Bits — LeftoverLocals (2024)](https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/)؛ [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969)

درس‌آموخته‌ها:

- به‌روزرسانی درایورهای GPU
- پاک‌سازی حافظه پس از استنتاج (inference)
- جداسازی فرایندها در محیط‌های GPU چندمستأجری (multi-tenant)

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969)؛ Trail of Bits - [LeftoverLocals (2024)](https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [جداسازی GPU](16-kubernetes-deployment-reference.md#جداسازی-gpu-و-استنتاج-اشتراکی) (فصل ۱۶)
- [ادعاها و شواهد - LeftoverLocals](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## آسیب‌پذیری‌های MLflow و پلتفرم MLOps — **رخداد مستندشده**

چندین `CVE` پلتفرم `MLflow` را تحت تأثیر قرار می‌دهند (برای مثال، پیمایش مسیر (path traversal) و ضعف‌های احراز هویت در نسخه‌های پیشین). رجیستری و ردیابی آزمایش‌های (experiment tracking) وصله‌نشده و بدون سخت‌سازی می‌توانند اعتبارنامه‌های ابری و آرتیفکت‌ها را در معرض افشا قرار دهند.

**مرجع:** [NVD — فهرست CVEهای MLflow](https://nvd.nist.gov/vuln/search/results?query=mlflow)؛ [مشاوره‌های امنیتی MLflow](https://github.com/mlflow/mlflow/security/advisories)

درس‌آموخته‌ها:

- وصله‌گذاری منظم پلتفرم MLOps
- احراز هویت و بخش‌بندی شبکه (network segmentation)
- عدم در معرض اینترنت قرار دادن MLflow بدون احراز هویت

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [NVD - فهرست CVEهای MLflow](https://nvd.nist.gov/vuln/search/results?query=mlflow)
- [مشاوره‌های امنیتی MLflow](https://github.com/mlflow/mlflow/security/advisories)

**راهنمای پیاده‌سازی (همین راهنما)**
- [آسیب‌پذیری‌های زیرساخت MLOps](05-model-artifact-supply-chain.md#آسیبپذیریهای-زیرساخت-mlops) (فصل ۵)

## پلتفرم ClearML و یادگیری سردرگم (Confused Learning) — **رخداد مستندشده**

پژوهش `HiddenLayer` بر روی پلتفرم `ClearML` نشان داد مهاجمی که یک عامل (agent) را به خطر بیندازد یا فراداده‌ها (metadata) را دستکاری کند، می‌تواند کل خط لوله آموزش (training pipeline) را مسموم سازد (حمله‌ای که با نام `Confused Learning` شناخته می‌شود).

**مرجع:** HiddenLayer (*NOT SO CLEAR: How MLOps Solutions Can Muddy the Waters of Your Supply Chain*) از طریق [HiddenLayer Innovation Hub](https://www.hiddenlayer.com/innovation-hub)؛ مشاوره‌های امنیتی: [CVE-2024-24590](https://nvd.nist.gov/vuln/detail/CVE-2024-24590)، [CVE-2024-24591](https://nvd.nist.gov/vuln/detail/CVE-2024-24591)

درس‌آموخته‌ها:

- سخت‌سازی عامل‌های MLOps
- استفاده از فهرست‌های مجاز (allowlist) برای آرتیفکت‌ها
- جداسازی محیط‌های آموزش از یکدیگر

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- HiddenLayer (*NOT SO CLEAR*، ۲۰۲۴) — [Innovation Hub](https://www.hiddenlayer.com/innovation-hub)؛ [CVE-2024-24590](https://nvd.nist.gov/vuln/detail/CVE-2024-24590)، [CVE-2024-24591](https://nvd.nist.gov/vuln/detail/CVE-2024-24591)

**راهنمای پیاده‌سازی (همین راهنما)**
- [رده‌بندی مسموم‌سازی در طول چرخه حیات](05-model-artifact-supply-chain.md#ردهبندی-مسمومسازی-در-طول-چرخه-حیات) (فصل ۵)
- [ادعاها و شواهد - SILENT SABOTAGE / ClearML](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## رخداد SILENT SABOTAGE (ربات تبدیل HuggingFace) — **رخداد مستندشده**

در یک حمله واقعی به زنجیره تأمین، مهاجمان از یک ربات عمومی در HuggingFace که وظیفه تبدیل مدل‌های `pickle` به `safetensors` را داشت سوءاستفاده کردند تا کد مخرب را در آرتیفکت‌های به‌ظاهر ایمن بگنجانند.

**مرجع:** [HiddenLayer — SILENT SABOTAGE](https://hiddenlayer.com/research/silent-sabotage/)

درس‌آموخته‌ها:

- تغییر قالب به `safetensors` به‌تنهایی امنیت را تضمین نمی‌کند.
- ابزارها و ربات‌های تبدیل، خود یک سطح حمله (attack surface) به‌شمار می‌آیند.
- پویش (scanning) آرتیفکت‌ها باید حتی برای قالب‌های ایمن نیز انجام شود.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- HiddenLayer - [SILENT SABOTAGE](https://hiddenlayer.com/research/silent-sabotage/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [زنجیره تأمین هوش مصنوعی](05-model-artifact-supply-chain.md#زنجیره-تأمین-هوش-مصنوعی) (فصل ۵)
- [ادعاها و شواهد - SILENT SABOTAGE / ClearML](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## اجرای کد از راه دور (RCE) ناشی از دی‌سریال‌سازی در BentoML و LangChain — **رخداد مستندشده**

آسیب‌پذیری‌های `CVE` پیشین در `BentoML` و `LangChain` مسیرهای دی‌سریال‌سازی ناامن (unsafe deserialization) را ممکن می‌ساختند که هنگام بارگذاری آرتیفکت‌های مخرب، به `RCE` روی میزبان‌های استنتاج یا ابزارسازی منجر می‌شدند.

**مرجع:** [CVE-2025-27520 (اجرای کد از راه دور ناشی از دی‌سریال‌سازی در BentoML)](https://nvd.nist.gov/vuln/detail/CVE-2025-27520)؛ [CVE-2025-68664 (تزریق سریال‌سازی در هسته LangChain)](https://nvd.nist.gov/vuln/detail/CVE-2025-68664)؛ [مشاوره‌های امنیتی LangChain](https://github.com/langchain-ai/langchain/security/advisories)

درس‌آموخته‌ها:

- غیرفعال‌سازی دی‌سریال‌سازی ناامن
- اجرای ایزوله (Sandbox) برای سرویس‌دهی مدل (model serving)
- به‌روزرسانی فوری پس از انتشار CVE

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [CVE-2025-27520 (اجرای کد از راه دور ناشی از دی‌سریال‌سازی در BentoML)](https://nvd.nist.gov/vuln/detail/CVE-2025-27520)
- [CVE-2025-68664 (تزریق سریال‌سازی در هسته LangChain)](https://nvd.nist.gov/vuln/detail/CVE-2025-68664)
- [مشاوره‌های امنیتی LangChain](https://github.com/langchain-ai/langchain/security/advisories)

**راهنمای پیاده‌سازی (همین راهنما)**
- [ریسک قالب‌های ناامن](05-model-artifact-supply-chain.md#ریسک-فرمتهای-ناامن) (فصل ۵)
- [ادعاها و شواهد - اجرای کد از راه دور ناشی از دی‌سریال‌سازی در BentoML / LangChain](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## پلتفرم HuggingFace: مدل‌های ناامن در مقیاس گسترده — **رخداد مستندشده**

ابزار `ModelScan` و پژوهش شرکت ReversingLabs (فوریه ۲۰۲۵) بیش از ۳٬۳۰۰ مدل ناامن را در HuggingFace شناسایی کردند—که عمدتاً مبتنی بر اجرای کد از راه دور (RCE) با `pickle` بودند.

**مرجع:** [ReversingLabs — مدل‌های یادگیری ماشین ناامن در Hugging Face (۲۰۲۵)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)

درس‌آموخته‌ها:

- پویش اجباری پیش از بارگذاری
- ترجیح `safetensors` بر `pickle`
- فهرست مجاز منابع مدل (allowlist)

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- ReversingLabs - [مدل‌های یادگیری ماشین ناامن در Hugging Face (۲۰۲۵)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)

**راهنمای پیاده‌سازی (همین راهنما)**
- [کنترل‌های امنیتی مدل](05-model-artifact-supply-chain.md#کنترلهای-امنیتی-مدل) (فصل ۵)
- [ادعاها و شواهد - مدل‌های ناامن HuggingFace](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## الگوی افشای کلید API عامل (Agent) — **الگوی توصیفی**

در معماری‌های عامل‌محور (agent)، نگهداری کلیدهای API ارائه‌دهندگان در پرامپت‌ها، پیکربندی ابزارها، یا حافظه عامل یک مسیر افشای واقع‌بینانه ایجاد می‌کند: مهاجمی که به تزریق پرامپت (prompt injection) یا دستکاری خروجی ابزار دست یابد می‌تواند باعث شود عامل اعتبارنامه‌ها را از زمینه (context) نشت دهد. این مورد یک **الگوی طراحی است که باید از آن پرهیز کرد**، نه یک رخداد منفرد مستندشده از یک فروشنده.

درس‌آموخته‌ها:

- دروازه پراکسی (Proxy gateway) برای کلیدهای API (عامل هرگز نباید کلید واقعی را ببیند)
- چرخش فوری کلید (key rotation) پس از رخداد
- جداسازی اعتبارنامه‌ها از زمینه مدل

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (2025): `LLM02` (افشای داده‌های حساس)
- OWASP Agentic: `ASI02` (سوءاستفاده از ابزار که مسیرهای دسترسی به اعتبارنامه‌ها را فراهم می‌کند)

**راهنمای پیاده‌سازی (همین راهنما)**
- [دروازه نیت (Intent Gate)](08-agentic-ai-security.md#دروازه-قصد-intent-gate) (فصل ۸)
- [مدیریت کلید و راز](05-model-artifact-supply-chain.md#مدیریت-کلید-و-راز) (فصل ۵)

**یادداشت‌های عملیاتی و محدوده**
- *افشای کلید API عامل یک ضدالگوی طراحی توصیفی است، نه یک CVE منفرد از یک فروشنده*

## اجرای کد از راه دور مبتنی بر Pickle در مخازن مدل — **رخداد مستندشده (رده الگو)**

مدل‌های منتشرشده در قالب‌های ناامن مانند `pickle` می‌توانند هنگام بارگذاری کد اجرا کنند. پژوهش‌ها و پویش‌های گسترده (ببینید مورد HuggingFace در بالا و فصل ۵) مواجهه گسترده با این ریسک را مستند کرده‌اند.

درس‌آموخته‌ها:

- بارگذاری مدل باید در محیط ایزوله (sandbox) انجام شود.
- قالب‌های ناامن باید محدود یا ممنوع شوند.
- ابزار `ModelScan` و کنترل‌های آرتیفکت باید پیش از بارگذاری اجرا شوند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- ReversingLabs - [مدل‌های یادگیری ماشین ناامن در Hugging Face (۲۰۲۵)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)
- MITRE ATLAS: `AML.T0058` (انتشار مدل‌های مسموم‌شده)

**راهنمای پیاده‌سازی (همین راهنما)**
- [ریسک قالب‌های ناامن](05-model-artifact-supply-chain.md#ریسک-فرمتهای-ناامن) (فصل ۵)
- [مورد مدل‌های ناامن HuggingFace](#پلتفرم-huggingface-مدلهای-ناامن-در-مقیاس-گسترده-رخداد-مستندشده) (همین فصل)

## حمله PoisonGPT و زنجیره تأمین هوش مصنوعی — **رخداد مستندشده (نمایش پژوهشی)**

در نمایش پژوهشی `PoisonGPT` (Mithril Security، ۲۰۲۳)، پژوهشگران به‌صورت عمدی یک مدل مسموم‌شده GPT-2 را در Hugging Face بارگذاری کردند تا نشان دهند یک رجیستری عمومی می‌تواند مدلی دارای در پشتی (backdoor) را تحویل دهد که در عین ظاهر مشروع، خروجی تحت کنترل مهاجم تولید می‌کند. ریسک اصلی، اعتماد به زنجیره تأمین در هاب‌های عمومی مدل است—نه صرفاً تشابه‌نامی (typosquatting).

**مرجع:** Mithril Security — *PoisonGPT* (۲۰۲۳) ([وبلاگ Mithril Security](https://blog.mithrilsecurity.io/)، [GitHub](https://github.com/mithril-security))

درس‌آموخته‌ها:

- استفاده از فهرست‌های مجاز (allowlist) برای منابع مدل
- بررسی امضا (signature) و منشأ (provenance)
- ثبت هش (hash) مدل پایه
- کنترل نام‌های مشابه و تشابه‌نامی (تکمیلی؛ خود PoisonGPT یک بارگذاری عمدی مسموم‌شده بود، نه برخورد نام‌گذاری)

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- Mithril Security - *PoisonGPT* (۲۰۲۳) ([وبلاگ](https://blog.mithrilsecurity.io/)، [GitHub](https://github.com/mithril-security))

**راهنمای پیاده‌سازی (همین راهنما)**
- [منشأ و امضا](05-model-artifact-supply-chain.md#منشأ-و-امضا) (فصل ۵)
- [ادعاها و شواهد - PoisonGPT](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## تزریق پرامپت (Prompt Injection) در سامانه‌های عمومی — **رخداد مستندشده (رده)**

گزارش‌های عمومی شامل دور زدن حفاظ‌های چت‌بات‌ها (guardrails)، نشت دستورالعمل‌ها (instruction leakage) و شکستن محدودیت‌ها (jailbreaks) در محصولات LLM رو به مشتری هستند (برای مثال، تعاملات اولیه Bing/Sydney و الگوهای سوءاستفاده از افزونه‌های ChatGPT). وجود `CVE` مشخص در این موارد نادر است؛ این مورد را به‌عنوان یک رده تهدید عملیاتی در نظر بگیرید که نیازمند تیم قرمز (red team) مستمر است.

**مرجع:** OWASP LLM Top 10 `LLM01`؛ [پایگاه داده رخدادهای هوش مصنوعی](https://incidentdatabase.ai/) (جستجو: prompt injection)

درس‌آموخته‌ها:

- امنیت LLM صرفاً با پرامپت حل نمی‌شود.
- `Gateway` و `Output Gate` ضروری هستند.
- آزمون تیم قرمز باید به‌طور مستمر انجام شود.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (2025): `LLM01`
- [پایگاه داده رخدادهای هوش مصنوعی](https://incidentdatabase.ai/) (جستجو: prompt injection)

**راهنمای پیاده‌سازی (همین راهنما)**
- [تزریق پرامپت مستقیم و غیرمستقیم](07-llm-rag-security.md#تزریق-پرامپت-مستقیم-و-غیرمستقیم) (فصل ۷)
- [برنامه تیم قرمز](06-pipeline.md#برنامه-تیم-قرمز-و-آهنگ-آزمون-امنیتی) (فصل ۶)

## استفاده سایه‌ای از LLM (Shadow LLM) و مرز داده — **رخداد مستندشده**

وارد کردن کد منبع، لاگ‌ها یا داده‌های مشتریان توسط کارکنان به ابزارهای عمومی LLM، داده‌ها را به بیرون از مرز سازمانی منتقل می‌کند. شرکت سامسونگ به‌طور عمومی گزارش داد که پس از چسباندن (paste) کد حساس در سرویس ChatGPT، استفاده از آن را محدود کرده است (۲۰۲۳)؛ الگوهای مشابه بسیاری از سازمان‌ها را تحت تأثیر قرار می‌دهند.

**مرجع:** [Reuters — سیاست نشت ChatGPT در سامسونگ (۲۰۲۳)](https://www.reuters.com/technology/samsung-bans-use-generative-ai-tools-like-chatgpt-after-april-internal-data-leak-2023-05-02/)

درس‌آموخته‌ها:

- وجود یک خط‌مشی شفاف برای استفاده از LLMهای عمومی الزامی است.
- داده‌های عملیاتی (production data) نباید وارد سرویس‌های عمومی شوند.
- دروازه سازمانی و `DLP` خروجی باید فعال باشند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Reuters - سیاست نشت ChatGPT در سامسونگ (۲۰۲۳)](https://www.reuters.com/technology/samsung-bans-use-generative-ai-tools-like-chatgpt-after-april-internal-data-leak-2023-05-02/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [حاکمیت هوش مصنوعی سایه‌ای](11-governance-evidence.md#حاکمیت-هوش-مصنوعی-سایه-shadow-ai) (فصل ۱۱)
- [ادعاها و شواهد - هوش مصنوعی سایه‌ای](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## تزریق پرامپت غیرمستقیم در Copilot و RAG — **رخداد مستندشده (پژوهش)**

پژوهش Greshake و همکاران (۲۰۲۳) تزریق غیرمستقیم از طریق محتوای بازیابی‌شده (retrieved content) در برنامه‌های یکپارچه‌شده با LLM را نشان داد؛ ابزار Microsoft Copilot و ابزارهای مشابه از آن زمان برای دستکاری مبتنی بر بازیابی (retrieval-mediated manipulation) مورد مطالعه قرار گرفته‌اند.

**مرجع:** Greshake, K. et al. (2023). "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"؛ [راهنمای امنیتی Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

درس‌آموخته‌ها:

- منابع بیرونی باید نامعتمد فرض شوند.
- خروجی بازیابی باید پاک‌سازی (sanitize) شود.
- زمینه (context) نباید بدون کنترل وارد مدل شود.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- Greshake, K. et al. (2023). "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"
- [راهنمای امنیتی Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**راهنمای پیاده‌سازی (همین راهنما)**
- [مسموم‌سازی بازیابی (Retrieval Poisoning)](07-llm-rag-security.md#مسمومسازی-بازیابی) (فصل ۷)
- [ادعاها و شواهد - تزریق غیرمستقیم](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

## ابزارهای هوش مصنوعی در DevOps — **الگوی توصیفی**

یکپارچه‌سازی هوش مصنوعی در گردش کار توسعه—مانند پیشنهاد کد یا گفتگو روی یک مخزن (repository)—سطح حمله را به کد، رازها (secrets) و مجوزهای مخزن گسترش می‌دهد. یکپارچه‌سازی‌های IDE و CI مجهز به هوش مصنوعی نیازمند مدل تهدیدی جداگانه از APIهای تولیدی LLM هستند.

درس‌آموخته‌ها:

- دسترسی مدل به مخزن باید بر اساس مجوزهای واقعی کاربر محدود شود.
- زمینه‌ای که به مدل ارسال می‌شود نباید شامل رازها یا داده‌های حساس باشد.
- پویش رازها (secret scanning) همچنان یک کنترل الزامی در `DevSecOps` و `MLSecOps` است.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (2025): `LLM03` (زنجیره تأمین)
- OWASP ASI: `ASI02` (دسترسی بیش از حد به ابزار/مخزن)

**راهنمای پیاده‌سازی (همین راهنما)**
- [ضدالگوهای رایج](09-anti-patterns.md#ضدالگوهای-رایج) (فصل ۹)
- [معماری مرجع عامل](08-agentic-ai-security.md#معماری-مرجع-عامل-agent-reference-architecture) (فصل ۸)

**یادداشت‌های عملیاتی و محدوده**
- *ریسک‌های یکپارچه‌سازی هوش مصنوعی در DevOps یک الگوی توصیفی برای مدل‌سازی تهدید است، نه یک CVE منتشرشده منفرد*

## سیستم RAG در پایگاه دانش سازمانی — **الگوی توصیفی**

هنگامی که تمام دانش سازمانی بدون فیلترگذاری در یک `Vector DB` وارد (ingest) می‌شود، گفتگوی داخلی می‌تواند به مسیری برای افشای اسناد تبدیل شود. اگر فهرست کنترل دسترسی (`ACL`) در زمان بازیابی اعمال نشود، کاربر ممکن است پاسخ‌هایی مبتنی بر اسنادی دریافت کند که مجوز مشاهده آن‌ها را ندارد.

درس‌آموخته‌ها:

- کنترل دسترسی (`ACL`) باید در زمان پرس‌وجو (query time) اعمال شود.
- استفاده از یک ایندکس مشترک میان مستأجران (tenants) خطرناک است.
- آزمون نشت بازیابی باید بخشی از خط لوله باشد.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (2025): `LLM04` (مسموم‌سازی پیکره RAG)
- MITRE ATLAS: `AML.T0070` (مسموم‌سازی RAG)

**راهنمای پیاده‌سازی (همین راهنما)**
- [کنترل‌های سه‌لایه در RAG](07-llm-rag-security.md#کنترلهای-سهلایه-در-rag) (فصل ۷)
- [RAG بدون مرز امنیتی](09-anti-patterns.md#سامانه-rag-بدون-مرز-امنیتی) (فصل ۹)

**یادداشت‌های عملیاتی و محدوده**
- *شکست ACL در RAG سازمانی یک الگوی توصیفی است؛ آن را با مدل مستأجر و رده‌بندی داده‌های خود نگاشت دهید*

## آزمایشگاه تیم قرمز MCP — **الگوی توصیفی**

از [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) و [mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) استفاده کنید تا پیش از استقرار تولیدی MCP، تیم‌ها را در زمینه مسموم‌سازی ابزار (tool poisoning)، کشیدن فرش از زیر پا (rug pulls) و سایه‌زنی میان‌سروری (cross-server shadowing) آموزش دهید. تمرین‌های آزمایشگاهی را با **Snyk Agent Scan** یا **mcps-audit** همراه کنید تا شرکت‌کنندگان خروجی پویشگر را روی پیکربندی‌های آسیب‌پذیر ببینند.

اصلاحات را با استفاده از [چک‌لیست امنیتی SlowMist MCP](https://github.com/slowmist/MCP-Security-Checklist) به‌عنوان کاربرگ خودارزیابی اعتبارسنجی کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server)
- [mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments)
- [چک‌لیست امنیتی SlowMist MCP](https://github.com/slowmist/MCP-Security-Checklist)
- OWASP MCP Top 10: `MCP03`، `MCP09`

**راهنمای پیاده‌سازی (همین راهنما)**
- [امنیت Model Context Protocol (MCP)](07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) (فصل ۷)
- [ادعاها و شواهد - آزمایشگاه امنیتی MCP](15-conclusion-appendix.md#پیوست-ادعاها-و-شواهد) (فصل ۱۵)

**یادداشت‌های عملیاتی و محدوده**
- *آزمایشگاه تیم قرمز MCP یک الگوی آموزشی با استفاده از پیکربندی‌های عمداً آسیب‌پذیر است - نه یک کنترل تولیدی*

## خلاصه درس‌آموخته‌ها

| الگوی شکست | کنترل کلیدی |
|---|---|
| مدل مسموم‌شده از مخزن عمومی | امضا، فهرست مجاز، پویش |
| تزریق پرامپت | دروازه، حفاظ، تیم قرمز |
| نشت داده به LLM عمومی | خط‌مشی، DLP، آموزش کارکنان |
| سیستم RAG بدون ACL | احراز مجوز در زمان بازیابی |
| عامل با دسترسی بیش از حد | دسترسی محدودشده به ابزار و دروازه نیت |
| سرورهای MCP بدون حاکمیت | فهرست مجاز، دروازه، Agent Scan / mcps-audit |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- مدخل‌های CVE/NVD استنادشده در هر مورد بالا
- مطالعات MITRE ATLAS در مواردی که نگاشت شده‌اند

**راهنمای پیاده‌سازی (همین راهنما)**
- [ضدالگوها](09-anti-patterns.md) (فصل ۹)

## اصل عملی

در بیشتر رخدادها، شکست صرفاً از خود مدل نیست. شکست از اعتماد بیش از حد به داده، ابزارها، زنجیره تأمین، زمینه یا کاربر ناشی می‌شود.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- مطالعات موردی MITRE ATLAS: https://atlas.mitre.org/

**راهنمای پیاده‌سازی (همین راهنما)**
- [خلاصه درس‌آموخته‌ها](#خلاصه-درسآموختهها) (همین فصل)
- [ضدالگوها](09-anti-patterns.md) (فصل ۹)
