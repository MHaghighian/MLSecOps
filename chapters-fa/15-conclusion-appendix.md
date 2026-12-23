# فصل ۱۵: جمع‌بندی و پیوست‌ها

## جمع‌بندی

`MLSecOps` پاسخی به این واقعیت است که سامانه‌های هوش مصنوعی صرفاً نرم‌افزارهای کلاسیک نیستند. این سامانه‌ها با داده، مدل‌ها، آرتیفکت‌ها (`Artifacts`)، پرامپت‌ها، `RAG`، حافظه، ابزارها، ایجنت‌ها (`Agents`) و رفتاری احتمالی (Probabilistic) سر و کار دارند؛ بنابراین امنیت آن‌ها باید در سراسر چرخه عمر توزیع شود.

در این راهنما، امنیت از لایه داده آغاز شد، به مدل و زنجیره تأمین گسترش یافت، با نقاط کنترل چرخه عمر (`Lifecycle Control Points`) و تصمیم‌های انتشار مدیریت شد، در زمان اجرا (`Runtime`) با گاردریل‌ها (`Guardrails`) و تله‌متری ادامه یافت و سرانجام از طریق بسته شواهد (`Evidence Pack`) و حاکمیت، ممیزی‌پذیر (Auditable) شد.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر OpenSSF MLSecOps (۲۰۲۵)
- NIST AI RMF 1.0

**راهنمای پیاده‌سازی (این راهنما)**
- [نمای کلی چرخه حیات](01-intro.md#نمای-کلی-چرخه-عمر) (فصل ۱)
- [نقاط کنترل چرخه حیات](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)
- [بسته شواهد (Evidence Pack) چیست؟](11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) (فصل ۱۱)

## اصول کلیدی

| اصل | توضیح |
|---|---|
| امنیت مستمر است | یک آزمون تکی پیش از انتشار کافی نیست. |
| داده یک دارایی امنیتی است | داده‌های مسموم‌شده یا حساس می‌توانند یک مدل را ناامن کنند. |
| مدل‌ها باید قابل ردیابی باشند | بدون منشأ (`Provenance`) و امضا، یک مدل قابل اعتماد نیست. |
| زمان اجرا (`Runtime`) حیاتی است | بسیاری از حملات LLM و ایجنت‌ها (`Agents`) در زمان اجرا رخ می‌دهند. |
| شواهد باید خودکار باشند | ممیزی دستی پس از وقوع رخداد قابل اتکا نیست. |

> **آخرین بازبینی:** نوامبر ۲۰۲۶. این راهنما بازتاب‌دهنده چارچوب‌ها و پژوهش‌های منتشرشده تا اواخر سال ۲۰۲۶ است. با توجه به سرعت تغییر در LLM و هوش مصنوعی ایجنتی (`Agentic AI`)، خوانندگان باید به‌طور دوره‌ای نسخه‌های جدید `OWASP LLM Top 10`، `MITRE ATLAS`، `NIST IR 8596` و استانداردهای `CycloneDX` را بررسی کنند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (۲۰۲۵)
- MITRE ATLAS
- افزونه‌های AI/ML استاندارد CycloneDX

**راهنمای پیاده‌سازی (این راهنما)**
- [اصول MLSecOps](01-intro.md#اصول-mlsecops) (فصل ۱)

## چک‌لیست فشرده

| حوزه | پرسش |
|---|---|
| داده (`Data`) | آیا منشأ، نسخه، مالک و سطح حساسیت داده تعریف شده است؟ |
| مدل (`Model`) | آیا مدل اسکن، آزمون و امضا شده است؟ |
| زنجیره تأمین (`Supply chain`) | آیا `SBOM/AI-BOM` تولید شده است؟ |
| کنترل‌های چرخه عمر | آیا نقاط تصمیم الزامی در صورت شکست معیارهای بحرانی، انتشار را مسدود یا ارجاع (`Escalate`) می‌کنند؟ |
| `RAG` | آیا `ACL` در زمان بازیابی (`Retrieval`) اعمال می‌شود؟ |
| ایجنت (`Agent`) | آیا هر فراخوانی ابزار از یک `Intent Gate` عبور می‌کند؟ |
| `MCP` | آیا سرورهای MCP در فهرست مجاز (`Allowlist`) قرار دارند، اسکن می‌شوند و از طریق یک دروازه (`Gateway`) هدایت می‌شوند؟ |
| هوش مصنوعی سایه (`Shadow AI`) | آیا استفاده غیرمجاز از LLM در مدل تهدید و `AI-AUP` پوشش داده شده است؟ |
| `K8s` / زیرساخت | آیا فضای نام‌های استنتاج (`Inference Namespaces`) با `NetworkPolicy` و پذیرش ایمیج امضاشده (`Signed-image Admission`) ایزوله شده‌اند؟ |
| زمان اجرا (`Runtime`) | آیا پرامپت، پاسخ، بازیابی و فراخوانی ابزار ثبت (`Log`) می‌شوند؟ |
| `SOC` | آیا رخدادهای هوش مصنوعی به `SIEM` ارسال می‌شوند؟ |
| حاکمیت (`Governance`) | آیا یک بسته شواهد (`Evidence Pack`) ممیزی‌پذیر وجود دارد؟ |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- NIST AI RMF: Map / Govern (چک‌لیست پوشش کنترل‌ها)

**راهنمای پیاده‌سازی (این راهنما)**
- [خط مبنای حداقل امنیت](06-pipeline.md#حداقل-خط-مبنای-امنیتی) (فصل ۶)
- [چک‌لیست عملیاتی محیط تولید](#چکلیست-عملیاتی-محیط-تولید) (همین فصل)

## چک‌لیست عملیاتی محیط تولید

این چک‌لیست مکمل حداقل خط مبنا و عملیات روز دوم (`Day-2`) است. اگر با محدودیت زمان روبه‌رو هستید، ابتدا کنترل‌های `MUST` چرخه عمر و کنترل‌های `Runtime/SOC` را ببندید. هر کنترل باید مالک، تناوب اجرا و شواهد مشخصی داشته باشد.

### ماتریس RACI حداقلی

| فعالیت | R (مسئول اجرا) | A (پاسخگو) | C (مشورت‌شونده) | I (مطلع‌شونده) |
|---|---|---|---|---|
| مدل تهدید (`Threat Model`) | امنیت محصول (`Product Security`) | CISO / مدیر هوش مصنوعی | حقوقی، حاکمیت داده | سرپرست مهندسی |
| کنترل‌های تصمیم انتشار چرخه عمر | `MLOps` | مدیر مهندسی پلتفرم | امنیت | مالک مدل |
| گاردریل‌های زمان اجرا (`Runtime Guardrails`) | پلتفرم / `AppSec` | مالک مدل | `SOC` | حریم خصوصی (`Privacy`) |
| هشدار `SOC` / پاسخ به رخداد (`IR`) | تحلیلگر `SOC` | مدیر `SOC` | امنیت، `MLOps` | حقوقی در صورت نشت داده |
| بسته شواهد (`Evidence Pack`) / ممیزی | `MLOps` | انطباق (`Compliance`) | امنیت | ممیزی داخلی |

### داده و حریم خصوصی

| کنترل | مالک | تناوب | شواهد |
|---|---|---|---|
| `Data Contract` و `Schema Validation` | مهندس داده | هر دیتاست جدید | گزارش اعتبارسنجی در `MLflow/DVC` |
| `PII Detection & Masking` | حاکمیت داده | هر ورود داده (`Ingest`) | لاگ ماسک‌گذاری و نمونه ممیزی |
| ارزیابی `Membership Inference` | امنیت + ML | سالانه یا پس از مدل پرریسک | گزارش آزمون حریم خصوصی |
| ممیزی `Differential Privacy` | مسئول حریم خصوصی | سالانه | سند پیکربندی DP |

### مدل و زنجیره تأمین

| کنترل | مالک | تناوب | شواهد |
|---|---|---|---|
| `ModelScan` هنگام بارگذاری (`Load`) | `MLOps` | هر بیلد (`Build`) | گزارش ModelScan |
| `SBOM/AI-BOM` | `MLOps` | هر بیلد (`Build`) | فایل `CycloneDX` یا معادل |
| امضا و راستی‌آزمایی (`Signing and verify`) | `MLOps` | هر استقرار (`Deploy`) | `Cosign Attestation` |
| `ART / Adversarial Test` و پذیرش `ASR` | امنیت | هر مدل جدید | گزارش ART و مقایسه ASR با خط مبنا |
| اسرار (`Secrets`) در `Vault/KMS` | پلتفرم | هر چرخش کلید | لاگ ممیزی دسترسی |

### کنترل‌های چرخه حیات، CT، RAG و عامل (Agent)

| کنترل | مالک | تناوب | شواهد |
|---|---|---|---|
| مدل تهدید نسخه‌دار (`Versioned Threat Model`) | امنیت محصول | هر سرویس هوش مصنوعی جدید و سالانه | سند مدل تهدید |
| تصمیم انتشار بدون استثنای مستندنشده | `MLOps` | هر انتشار | لاگ تصمیم |
| اعتبارسنجی امنیتی برای LLM | امنیت | هر انتشار LLM | گزارش تیم قرمز (`Red Team`) و معیارها در مقایسه با خط مبنا |
| `CT` همراه با `Canary` و رگرسیون امنیتی | `MLOps` | هر بازآموزش (`Retrain`) | لاگ Canary و مقایسه با خط مبنا |
| فهرست مجاز `RAG` و پلی‌بوک بازنمایه‌سازی (`Reindex`) | مهندس ML | هر منبع جدید | هش ایندکس (`Index hash`) و آزمون رگرسیون |
| `Intent Gate` ایجنت، `HITL` و کلید توقف اضطراری (`Kill Switch`) | `AppSec` | هر انتشار ایجنت | آزمون سیاست (`Policy test`) و رانبوک (`Runbook`) |
| دروازه خروجی ابزار (`Tool output gate`) | `AppSec` | هر انتشار ایجنت | آزمون JSON/Markdown مخرب |
| عمق چندایجنتی (`Multi-agent depth`) و `PEP` در هر گام (`Hop`) | معمار | هر گراف جدید | نمودار و آزمون تشدید دسترسی |
| اسکن استاتیک سرور `MCP` | امنیت | هر انتشار سرور MCP | گزارش اسکن استاتیک (JSON/PDF) در Evidence Pack — مبتنی بر قابلیت؛ نمونه‌های ابزار در فصل‌های ۷ و ۱۲ |
| دروازه `MCP` و قفل‌کردن/پین‌کردن اسکیما (`Schema pin`) | پلتفرم | هر تغییر سرور MCP | پیکربندی دروازه + لاگ هش |
| کشف هوش مصنوعی سایه (`Shadow AI`) و سیاست استفاده مجاز (`AI-AUP`) | حاکمیت | فصلی + هنگام استخدام | گزارش CASB، دفتر ثبت استثناها |

### زمان اجرا (Runtime)، بومی ابری (Cloud-native) و SOC

| کنترل | مالک | تناوب | شواهد |
|---|---|---|---|
| `Inference Gateway` و گاردریل‌ها | پلتفرم | مستمر | معیارهای مسدودسازی/اجازه (`Block/allow`) |
| `K8s RBAC` و `NetworkPolicy` | پلتفرم | هر تغییر کلاستر (`Cluster`) | مانیفست در Git — [فصل ۱۶](16-kubernetes-deployment-reference.md) |
| پذیرش ایمیج امضاشده با `Kyverno` | پلتفرم | هر تغییر کلاستر | ClusterPolicy در Git |
| ممیزی ایستگاه کاری MCP (`Agent Scan`) | امنیت | ماهانه / هنگام تغییر سیاست IDE | گزارش اسکن |
| قواعد `CASB/DLP` برای هوش مصنوعی سایه | امنیت | مستمر | نمونه‌های هشدار + استثناهای AI-AUP |
| `Service Mesh mTLS/AuthZ` | پلتفرم | هر تغییر سرویس | سیاست‌های Mesh |
| جداسازی چندمستأجری (`Multi-tenant isolation`) | معمار | هر مستأجر جدید | نمودار و آزمون نفوذ |
| تله‌متری به `SIEM` و قواعد `ATLAS` | `SOC` | مستمر | هشدار نمونه و پلی‌بوک |
| پلی‌بوک جداگانه برای رانش داده (`Data Drift`) و رانش خصمانه (`Adversarial Drift`) | `SOC` | فصلی | رانبوک به‌روزشده |
| تنظیم قواعد (`Rule tuning`) و بازبینی مثبت کاذب (`FP`) | `SOC` | ماهانه | گزارش نرخ مثبت کاذب |
| SLA رخدادهای P1/P2 | مدیر `SOC` | هر رخداد | تیکت با زمان‌های تأیید (`Acknowledge`) و مهار (`Contain`) |

### حاکمیت و بسته شواهد (Governance and Evidence Pack)

| کنترل | مالک | تناوب | شواهد |
|---|---|---|---|
| بسته شواهد کامل برای هر استقرار | `MLOps` | هر استقرار | بسته امضاشده (`Signed bundle`) |
| مجموعه آزمون امنیتی در Git و خط مبنای رگرسیون | امنیت محصول | هر تغییر در کنترل یا گاردریل | هش مجموعه آزمون و امتیاز در مقایسه با خط مبنا |
| ذخیره‌سازی مقاوم در برابر دستکاری (`Tamper-evident`) | امنیت | ممیزی فصلی | قفل شیء (`Object lock`) و راستی‌آزمایی امضا |
| ردیابی پرامپت (`Prompt trace`) و اسنپ‌شات هنگام رخداد | `SOC` | هر رخداد | تیکت و آرتیفکت |
| پساکاوی (`Postmortem`) الزامی برای شدت بالا | مدیر مهندسی | هر رخداد | سند پساکاوی |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- ISO/IEC 42001: کنترل عملیاتی و موضوعات پاسخگویی
- NIST AI RMF: Govern / Manage

**راهنمای پیاده‌سازی (این راهنما)**
- [مسئولیت‌ها](11-governance-evidence.md#مسئولیتها) (فصل ۱۱)
- [پاسخ به رخداد](10-monitoring-soc-ir.md#پاسخ-به-رخداد) (فصل ۱۰)
- [مرجع استقرار کوبرنتیز](16-kubernetes-deployment-reference.md) (فصل ۱۶)

**یادداشت‌های عملیاتی و محدوده**
- *ستون‌های RACI، تناوب اجرا و شواهد، الگوهای عملیاتی نمونه هستند — آن‌ها را با ساختار سازمانی خود تطبیق دهید.*

## واژه‌نامه کوتاه

اصطلاحات پرکاربرد در این راهنما:

| اصطلاح | معنا |
|---|---|
| `MLSecOps` | به‌کارگیری امنیت در سراسر چرخه عمر سامانه‌های ML و هوش مصنوعی |
| `RAG` | بازیابی اسناد مرتبط و افزودن آن‌ها به زمینه (`Context`) مدل |
| `Prompt Injection` | تلاش برای تغییر رفتار مدل از طریق دستور مخرب |
| `Artifact` | آرتیفکت قابل ذخیره‌سازی مانند مدل، دیتاست، ایمیج یا مانیفست |
| `Provenance` | منشأ و مسیر ساخت یک دارایی؛ شامل داده، کد، وابستگی‌ها و فرایند ساخت |
| `Evidence Pack` | مجموعه ممیزی‌پذیر از شواهد ساخت، آزمون، انتشار و زمان اجرای مدل |
| `Control point (CP)` | گام شماره‌گذاری‌شده چرخه عمر (۱ تا ۱۰) که در آن شواهد تولید یا تصمیمی گرفته می‌شود ([فصل ۶](06-pipeline.md)) |
| `Release decision` | تصمیم مسدودکننده سیاست (`go/no-go`) در **CP 4، 7 یا 8** (`CP 7` در سطح ۲+ مسدودکننده است) |
| `Integrity checkpoint` | **CP 9** — در صورت نبود شواهد امضا/تأییدیه رمزنگاری‌شده/راستی‌آزمایی یا پیکربندی API مدیریت‌شده، **ذخیره/استقرار** را مسدود می‌کند؛ چهارمین تصمیم سیاست انتشار نیست |
| `Maturity Level` | سطح بلوغ برنامه (۰ تا ۳) در [فصل ۱۴](14-maturity-roadmap.md)؛ ادعای گواهینامه نیست |
| `Guardrail` | کنترل ورودی، خروجی یا رفتار مدل در زمان اجرا |
| `Intent Gate` | کنترل مجوزدهی پیش از اقدام ایجنت یا فراخوانی ابزار |
| `Output Gate` | بررسی و اعتبارسنجی خروجی مدل یا ابزار پیش از تحویل به بخش پایین‌دست (`Downstream`) |
| `Tool Abuse` / `Tool Misuse` | یک مفهوم با دو نام؛ در `OWASP ASI` با شناسه `ASI02` مشخص می‌شود |
| `ASR` | `Attack Success Rate` — نرخ موفقیت حمله خصمانه نسبت به خط مبنا |
| `Security Decision Point` | نقطه تصمیمی که در آن انتشار مسدود، ارجاع (`Escalate`) یا با ریسک مستند پذیرفته می‌شود |
| `Fail-closed` | اگر کنترل یا دروازه‌ای تعریف‌نشده یا معیوب باشد، سامانه به‌جای عبور دادن درخواست، آن را مسدود می‌کند |
| `Baseline` (معیارها) | نسخه یا معیار مرجع امضاشده برای مقایسه مدل‌ها و آزمون‌های رگرسیون — با «حداقل خط مبنای امنیتی» (مجموعه کنترل‌های MUST در فصل ۶ / راهنمای شروع) یکسان **نیست** |
| `Minimum security baseline` | مجموعه کنترل‌های MUST بر اساس سطح بلوغ (`CP 4/8` مستندشده + `CP 7` ثبت‌شده + `CP 9` در سطح ۱؛ مسدودکننده `4/7/8` + `CP 9` در سطح ۲+) |
| `Attestation` | سند دیجیتالی (تأییدیه رمزنگاری‌شده) که اثبات می‌کند یک آرتیفکت با فرایند و سیاست مشخصی ساخته شده است |
| `SBOM` | فهرست موجودی اجزای نرم‌افزاری (بسته، نسخه، وابستگی) |
| `AI-BOM` / `ML-BOM` | فهرست موجودی اجزای هوش مصنوعی شامل داده، مدل پایه، معیارها و شواهد آموزش |
| `Policy-as-Code` | تبدیل سیاست امنیتی به قواعد قابل اجرا در جریان‌های کاری انتشار یا زمان اجرا |
| `Tamper-evident` | ذخیره‌سازی یا امضایی که در آن هر تغییر غیرمجاز قابل تشخیص است |
| `HITL` | `Human-in-the-Loop` — تأیید انسانی برای اقدامات پرریسک |
| `Canary Deployment` | انتشار تدریجی مدل جدید روی بخش کوچکی از ترافیک واقعی |
| `Data Drift` | تغییر در توزیع داده یا `Embedding` نسبت به خط مبنای آموزش |
| `Adversarial Drift` | تغییر در الگوی حمله در زمان اجرا؛ معمولاً با پرامپت‌ها یا فراخوانی‌های ابزار مشکوک همراه است |
| `Schema Validation` | بررسی ساختار JSON یا فیلدهای دارای نوع مشخص (`Typed`) و فهرست مجاز کلیدها |
| `Content-policy Enforcement` | اعمال اجازه، مسدودسازی یا حذف اطلاعات حساس (`Redact`) روی پرامپت یا خروجی |
| `Content Safety Check` | تشخیص دستورهای مخرب در متن، مانند `ignore previous` |
| `Action-policy Verification` | تطبیق ابزار برنامه‌ریزی‌شده با موتور سیاست مانند `OPA/Cedar` |
| `Constrained Decoding` | محدودسازی خروجی در سطح توکنایزر (`Tokenizer`)، مانند حالت JSON یا گرامر |
| `Semantic Consistency Check` | تطبیق پاسخ با زمینه بازیابی‌شده در `RAG` |

### مراجع / نگاشت منابع

**راهنمای پیاده‌سازی (این راهنما)**
- واژه‌شناسی هم‌راستا با [فصل ۱](01-intro.md)، [فصل ۶](06-pipeline.md)، [فصل ۹](09-anti-patterns.md) و [فصل ۱۱](11-governance-evidence.md)

**یادداشت‌های عملیاتی و محدوده**
- *تعاریف واژه‌نامه یک واژگان مشترک در سراسر این مدل مرجع می‌سازند و استاندارد الزامی بیرونی محسوب نمی‌شوند.*

## پیوست A: کارت مرجع تهدید، کنترل و ابزار

این کارت نسخه کامل و تجمیع‌شده جدول فصل ۱۲ است تا به‌عنوان مرجع سریع و مستقل هم در دسترس باشد. شرح تفصیلی هر کنترل و نگاشت لایه‌ای ابزارها در فصل ۱۲ آمده است.

> منبع اصلی: [فصل ۱۲](12-threat-control-tools-map.md)؛ در اینجا برای استفاده مستقل تکرار شده است — همگام نگه دارید.

| تهدید | چارچوب | سطح حمله | چرخه عمر | فاز | ریسک | کنترل اصلی | ابزار / مرحله |
|---|---|---|---|---|---|---|---|
| `Prompt Injection` | `LLM01` | پرامپت | استقرار/پایش | اجرا (`Execution`) | بحرانی (`Critical`) | دروازه + جداسازی در طراحی + آزمون‌ها | زمان اجرا / فصل ۷ |
| `Sensitive Data Leak` | `LLM02` | پرامپت/مدل | پایش | اجرا | بالا (`High`) | تعدیل خروجی (`Output moderation`) | دروازه (`Gateway`) |
| `Supply Chain Attack` | `LLM03` | مدل/زیرساخت | آموزش/استقرار | آماده‌سازی (`Staging`) | بحرانی | امضا و اسکن | بارگذاری (`Load`) |
| `Data Poisoning` | `ML02` | داده | آموزش | آماده‌سازی | بالا | اعتبارسنجی دیتاست | نقطه کنترل ۴ |
| `Model Poisoning / Backdoor` | `ML10` | مدل | آموزش | آماده‌سازی | بحرانی | آزمون درِ پشتی (`Backdoor test`) | `ART` |
| `Adversarial Evasion` | `ML01` | مدل | استقرار | اجرا | بالا | استحکام (`Robustness`) و اعتبارسنجی `ASR` | اعتبارسنجی امنیتی |
| `Model Artifact RCE` | — | مدل/زیرساخت | استقرار | آماده‌سازی | بحرانی | `ModelScan` | بارگذاری (`Load`) |
| `Retrieval Poisoning` | `LLM04` *(مسمومیت پیکره RAG)* | داده/پرامپت | استقرار | اجرا | بالا | ورود داده با فهرست مجاز (`Allowlist ingest`) | `RAG` |
| `Embedding Poisoning` | `LLM08` | داده | آموزش/استقرار | آماده‌سازی | بالا | بهداشت منبع (`Source hygiene`) | `RAG` |
| `Cross-tenant Leakage` | معماری/زیرساخت (مرتبط با `LLM08`) | زیرساخت | استقرار | اجرا | بحرانی | جداسازی فیزیکی (`Physical isolation`) | چندمستأجری (`Multi-tenant`) |
| `System Prompt Leakage` | `LLM07` | پرامپت | استقرار/پایش | اجرا | بحرانی | دروازه خروجی (`Output gate`) | دروازه (`Gateway`) |
| `Unbounded Consumption` | `LLM10` | API | پایش | اجرا | متوسط (`Medium`) | محدودسازی نرخ (`Rate limit`) | دروازه (`Gateway`) |
| `Gradient Leakage` | — | داده | آموزش | آماده‌سازی | بالا | تجمیع امن (`Secure aggregation`) | فدرال (`Federated`) |
| `Tool Misuse` | `ASI02` | ابزار | پایش | اجرا | بالا | `Intent Gate` | ایجنت (`Agent`) |
| `Model Collapse` | — | مدل | آموزش | آماده‌سازی | متوسط | ارزیابی تنوع (`Diversity evaluation`) | اعتبارسنجی امنیتی |
| `Overrefusal` | LLM | پرامپت | پایش | اجرا | متوسط | تنظیم آستانه (`Threshold tuning`) | دروازه (`Gateway`) |
| `Agent Memory Poisoning` | ASI | ابزار/پرامپت | پایش | اجرا | بالا | پاک‌سازی (`Sanitize`) و `TTL` | حافظه (`Memory`) |
| `Tool Output Injection` | `ASI/LLM01` | ابزار | پایش | اجرا | بالا | `Output Gate` | ایجنت (`Agent`) |
| `Multi-Agent Escalation` | ASI | ابزار | پایش | اجرا | بالا | `PEP` در هر گام (`Hop`) | چندایجنتی (`Multi-agent`) |
| `MCP Tool Poisoning` | `MCP03`/MCP09 | ابزار | استقرار/پایش | اجرا | بحرانی | دروازه + قفل‌کردن/پین‌کردن اسکیما (`Schema pin`) | `mcps-audit`، دروازه |
| `Shadow MCP Server` | MCP09 | ابزار/IDE | پایش | اجرا | بالا | فهرست مجاز + `Agent Scan` | ممیزی ایستگاه کاری |
| `Shadow AI Data Exfil` | حاکمیت | پرامپت | پایش | اجرا | بحرانی | `AI-AUP` + دروازه سازمانی | `CASB/DLP` |
| `K8s Inference Exposure` | زیرساخت | زیرساخت | استقرار | آماده‌سازی | بحرانی | `RBAC` + `NetworkPolicy` | مانیفست‌های فصل ۱۶ |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (۲۰۲۵)
- OWASP ML Top 10
- OWASP Agentic (`ASI02`)
- OWASP MCP Top 10 (`MCP03`, `MCP09`)

**راهنمای پیاده‌سازی (این راهنما)**
- [نگاشت اصلی](12-threat-control-tools-map.md#نگاشت-اصلی) (فصل ۱۲)؛ کارت تکراری برای استفاده مستقل در این پیوست

## پیوست B: نگاشت MITRE ATLAS

نگاشت دقیق‌تر `MITRE ATLAS` برای تحلیل `SOC` در فصل ۱۰ و نگاشت کنترل‌محور در فصل ۱۲ ارائه شده است؛ این جدول یک مرجع خلاصه است.

> منبع اصلی: [فصل ۱۲](12-threat-control-tools-map.md)؛ در اینجا برای استفاده مستقل تکرار شده است — همگام نگه دارید.

| تهدید | تکنیک | شناسه |
|---|---|---|
| `Prompt Injection` | `LLM Prompt Injection` | `AML.T0051` |
| `Jailbreak` | `LLM Jailbreak` | `AML.T0054` |
| `Data Poisoning` | `Poison Training Data` | `AML.T0020` |
| `Model Extraction` | `Exfiltration via AI Inference API` | `AML.T0024` |
| `Adversarial Evasion` | `Evade AI Model` | `AML.T0015` |
| `Supply Chain` | `Publish Poisoned Models` | `AML.T0058` |
| `RAG Poisoning` | `RAG Poisoning` | `AML.T0070` |
| `Retrieval Content Crafting` | `Retrieval Content Crafting` | `AML.T0066` |
| `Memory Poisoning` | `AI Agent Context Poisoning` | `AML.T0080` |
| `Tool Abuse` | `AI Agent Tool Invocation` | `AML.T0053` |
| `AI Reconnaissance` | `Discover AI Agent Configuration` | `AML.T0084` |
| `LLM Data Leakage` | `LLM Data Leakage` | `AML.T0057` |
| `Agent-tool Exfiltration` | `Exfiltration via AI Agent Tool Invocation` | `AML.T0086` |
| انتشار کرم هوش مصنوعی (`AI Worm Propagation`) *(در حال ظهور)* | `LLM Prompt Self-Replication` (نزدیک‌ترین تطابق)؛ مسمومیت RAG/زمینه مرتبط | `AML.T0061` |
| سوءاستفاده از منابع مدل (`Model Resource Abuse`) | `Cost Harvesting` | `AML.T0034` |

> **شماره‌گذاری پیوست‌ها:** پیوست C در پیش‌نویس‌های اولیه رزرو شده بود و در نسخه v0.1.2 حذف شد. شماره‌گذاری به پیوست D می‌پرد تا از شماره‌گذاری مجدد ارجاعات متقابل موجود جلوگیری شود. **پیوست E** (مرجع پیاده‌سازی) یک فصل مجزا است: [17-appendix-e-implementation-reference.md](17-appendix-e-implementation-reference.md).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- MITRE ATLAS: تکنیک‌های ذکرشده در جدول (برای مثال `AML.T0051`, `AML.T0020`, `AML.T0066`, `AML.T0070`, `AML.T0034`)

**راهنمای پیاده‌سازی (این راهنما)**
- [نگاشت MITRE ATLAS](12-threat-control-tools-map.md#نگاشت-mitre-atlas) (فصل ۱۲)
- [تحلیل تهدید با MITRE ATLAS](10-monitoring-soc-ir.md#تحلیل-تهدید-با-mitre-atlas) (فصل ۱۰)

## پیوست D: مرجع امنیت سرویس‌های هوش مصنوعی مدیریت‌شده

هنگامی که سازمان از مدل‌های میزبانی‌شده توسط ارائه‌دهنده (Azure OpenAI، Amazon Bedrock، Google Vertex AI یا مشابه آن) استفاده می‌کند و کنترلی بر وزن‌های مدل پایه (`Base model weights`) ندارد، از این چک‌لیست استفاده کنید.

### مسئولیت مشترک

| مواردی که معمولاً ارائه‌دهنده مدیریت می‌کند | مواردی که مشتری باید مدیریت کند |
|---|---|
| مدل پایه، وصله‌گذاری پلتفرم، ویژگی‌های ایمنی ارائه‌دهنده | مرز داده پرامپت/RAG، مجوزدهی مستأجر (`Tenant authz`)، دروازه، DLP، کلیدها، لاگ‌گیری، IR |
| SLA پلتفرم و گزینه‌های استقرار منطقه‌ای | بازبینی پیکربندی، تنظیمات ایمنی فعال‌شده، شواهد در نقاط کنترل ۸–۹ |

### چک‌لیست پیش از محیط تولید

- [ ] مرز مسئولیت مشترک در مدل تهدید مستند شده باشد ([فصل ۲](02-scope-risk-threat-model.md#مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده))
- [ ] شناسه مدل/استقرار تأییدشده، منطقه و نسخه API ثبت شده باشد (نقطه کنترل ۹)
- [ ] دروازه سازمانی یا پروکسی API وجود داشته باشد؛ بدون کلیدهای بلندمدت در کد برنامه
- [ ] `DLP` در ورودی پرامپت (`Prompt ingress`) و خروجی پاسخ (`Response egress`) فعال باشد
- [ ] فهرست مجاز دریافت `RAG` و `ACL` زمان بازیابی اعمال شود
- [ ] مجموعه آزمون تزریق پرامپت و نشت داده در نقطه کنترل ۷ اجرا شود ([راستی‌آزمایی فصل ۷](07-llm-rag-security.md#رویکرد-راستیآزمایی-llm))
- [ ] ثبت رخداد زمان اجرا به `SIEM` همراه با سیاست نگهداری و کنترل دسترسی انجام شود
- [ ] اگر ایجنت‌ها/ابزارها فعال‌اند: کنترل‌های [فصل ۸](08-agentic-ai-security.md) (`Intent Gate`، ابزارهای محدود به دامنه (`Scoped`)، `HITL`)
- [ ] سیاست هوش مصنوعی سایه، ابزارهای مصرف‌کننده غیرمجاز را برای همان کلاس داده مسدود کند ([فصل ۱۱](11-governance-evidence.md#حاکمیت-هوش-مصنوعی-سایه-shadow-ai))

### فیلدهای بسته شواهد (API مدیریت‌شده)

| فیلد | نمونه |
|---|---|
| `provider` | `azure-openai`, `bedrock`, `vertex` |
| `model_deployment_id` | نام استقرار یا نقطه پایانی (`Endpoint`) |
| `region` | `eastus`, `eu-west-1` |
| `api_version` | رشته نسخه API ارائه‌دهنده |
| `config_snapshot_hash` | هش تنظیمات ایمنی/فیلتر محتوا |
| `gateway_policy_version` | نسخه مجموعه قواعد دروازه داخلی |
| `security_validation_report` | URI گزارش آزمون نقطه کنترل ۷ |
| `release_decision` | رکورد تأیید نقطه کنترل ۸ |

### آمادگی انتشار OWASP v1 (راهنمای جامعه)

این راهنما یک **مرجع جامعه (`Community reference`)** است، نه یک انتشار رسمی OWASP. پیش از ارسال بیرونی یا انتشار عمده، بازبینان باید موارد زیر را تأیید کنند:

1. هم‌راستایی واژه‌شناسی در فصل‌های ۱، ۶، ۹ و ۱۱ (**نقاط کنترل** چرخه حیات و **تصمیم‌های انتشار**)
2. بیان صریح رابطه با OWASP در فصل ۱؛ بدون القای تأییدیه رسمی OWASP
3. علامت‌گذاری نمونه‌های ابزار به‌عنوان اطلاع‌رسانی (`Informative`)؛ دستورات فقط در پیوست فصل ۱۲
4. برچسب‌گذاری مطالعات موردی به‌عنوان مستندشده در برابر نمونه (`Documented vs illustrative`) (فصل ۱۳)
5. مستندسازی مسیرهای هوش مصنوعی مدیریت‌شده و ایجنت‌ها برای مخاطبانی که آموزش مدل انجام نمی‌دهند
6. به‌روزرسانی `CHANGELOG.md` و شماره نسخه در `README`

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (۲۰۲۵)
- مدل‌های مسئولیت مشترک ارائه‌دهندگان ابر (Azure، AWS، Google — مستندات فروشندگان)

**راهنمای پیاده‌سازی (این راهنما)**
- [مرجع امنیت سرویس‌های هوش مصنوعی مدیریت‌شده](02-scope-risk-threat-model.md#مرجع-امنیت-سرویسهای-هوش-مصنوعی-مدیریتشده) (فصل ۲)
- [رویکرد راستی‌آزمایی LLM](07-llm-rag-security.md#رویکرد-راستیآزمایی-llm) (فصل ۷)
- [فیلدهای بسته شواهد](#فیلدهای-بسته-شواهد-api-مدیریتشده) (همین پیوست)

**یادداشت‌های عملیاتی و محدوده**
- *چک‌لیست آمادگی انتشار مخصوص نگهدارندگان راهنمای جامعه است — نه الزامی برای ارسال به OWASP.*

## پیوست: نگاشت نمایه سایبری هوش مصنوعی (NIST IR 8596)

> **راهنمای پیش‌نویس اولیه (`iprd`) برای تحلیل شکاف — نه گواهینامه و نه کنترل‌های الزامی.** از این نگاشت برای بیان اولویت‌های محور `Secure` با زبان `CSF 2.0` استفاده کنید؛ ردیف‌ها را به‌عنوان چک‌لیست ممیزی قبول/رد (`pass/fail`) تلقی نکنید.

پل نمونه از نقاط کنترل چرخه حیات این راهنما به کارکردهای `CSF 2.0` بر اساس اولویت‌بندی در نمایه سایبری هوش مصنوعی (حوزه تمرکز **Secure**). جزئیات تشریحی: [فصل ۱۱](11-governance-evidence.md#پروفایل-امنیت-سایبری-هوش-مصنوعی-nist-نگاشت-csf).

| این راهنما (نقاط کنترل / موضوعات) | کارکرد CSF 2.0 | نمونه خروجی‌های نمایه سایبری هوش مصنوعی (Secure) |
|---|---|---|
| برنامه‌ریزی، مالکیت، سیاست استفاده مجاز هوش مصنوعی (`AI AUP`)، ریتم سیاست‌گذاری | Govern | `GV.OC-04/05`, `GV.PO-02`, `GV.SC-*` |
| فهرست موجودی مدل‌ها، ایجنت‌ها، APIها و دیتاست‌ها | Identify | `ID.AM-02/07/08`, `ID.AM-03` (کلاس‌های ترافیک هوش مصنوعی) |
| مدل تهدید شامل مسمومیت و حملات خصمانه | Identify | `ID.RA-01/03/04`؛ اطلاعات تهدید سایبری (`CTI`) از پژوهش‌های دانشگاهی جیل‌بریک (`ID.RA-02`) |
| کنترل دسترسی، هویت غیرانسانی ایجنت (`Agent NHI`)، حداقل امتیاز | Protect | `PR.AA-01`, `PR.AA-05` |
| یکپارچگی داده / مسمومیت / نشت | Protect | `PR.DS-01`, `PR.DS-10` |
| کنترل تغییر پیکربندی / ابرپارامتر (`Hyperparameter`) | Protect | `PR.PS-01` |
| اسکن‌ها و شواهد اعتبارسنجی `CP2–3 / CP7` | Protect / Detect | لاگ‌گیری `PR.PS-04`؛ خروجی اسکنرها به درون `Evidence Pack` |
| تله‌متری زمان اجرا، پایش رجیستری/دیتاست | Detect | `DE.CM-01/06/09` |
| تصمیم‌های انتشار **CP4 / CP7 / CP8**؛ پلی‌بوک‌های پاسخ به رخداد (`IR`) | Respond / Recover | `RS.AN-03/07`، یکپارچگی نسخه پشتیبان برای مدل‌ها/داده‌ها (`RC.RP`) |
| نقطه بررسی یکپارچگی **CP9** (امضا/راستی‌آزمایی یا پیکربندی مدیریت‌شده)؛ `Evidence Pack` / `AI-BOM` (`CP9–10`) | Govern / Protect | موضوع `GV.SC-02` AI SBOM (اولویت ۳ بخش Secure در پیش‌نویس iprd)؛ منشأ (`Provenance`) در فصل ۵ / فصل ۱۱ |

**دفاع / خنثی‌سازی (`Defend / Thwart`):** برای برنامه‌ریزی توانمندی‌های `SOC` (تشخیص به‌کمک هوش مصنوعی، تاب‌آوری در برابر فیشینگ/جعل عمیق مبتنی بر هوش مصنوعی) استفاده کنید — [فصل ۱۰](10-monitoring-soc-ir.md) را ببینید — و نه به‌عنوان جایگزینی برای کنترل‌های `Secure` بر روی خط لوله مدل.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- NIST IR 8596 iprd (۲۰۲۵): Cyber AI Profile. https://doi.org/10.6028/NIST.IR.8596.iprd
- NIST CSF 2.0؛ NIST AI RMF 1.0

**راهنمای پیاده‌سازی (این راهنما)**
- [فصل ۱۱ — نمایه سایبری هوش مصنوعی](11-governance-evidence.md#پروفایل-امنیت-سایبری-هوش-مصنوعی-nist-نگاشت-csf)
- [نقاط کنترل چرخه حیات](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)

## پیوست: ارجاع متقابل بندهای ISO/IEC 27090:2026

> **استاندارد راهنما (غیرقابل دریافت گواهینامه).** از [**ISO/IEC 27090:2026**](https://www.iso.org/standard/27090.html) (*امنیت سایبری — هوش مصنوعی (AI) — پرداختن به تهدیدات امنیتی و به خطر افتادن سامانه‌های هوش مصنوعی*، ISO/IEC JTC 1/SC 27) به‌عنوان استاندارد فنی اصلی تهدید/کنترل برای تغذیه ارزیابی‌های ریسک `ISO/IEC 42001` / `ISO/IEC 27001`، در اولویت نسبت به فهرست‌های تهدید جامعه در جاهایی که محدوده هم‌پوشانی دارد، استفاده کنید.

| مرجع ISO/IEC 27090:2026 | موضوع در ISO/IEC 27090:2026 | نگاشت به فصل راهنما و چرخه عمر |
|---|---|---|
| **بند ۵ (`5.1`)** | کنترل‌های مبتنی بر ریسک ISO/IEC 27002، حاکمیت هوش مصنوعی، مدل‌سازی تهدید، زنجیره تأمین و تیم قرمز | [فصل ۲](02-scope-risk-threat-model.md) · [فصل ۵](05-model-artifact-supply-chain.md) · [فصل ۶](06-pipeline.md) (`CP 1–10`) |
| **بند ۶.۲** | مسمومیت داده (آموزش/فاین‌تیونینگ/افزایش داده) | [فصل ۴](04-data-security-privacy.md) · [فصل ۵](05-model-artifact-supply-chain.md) · [فصل ۷ RAG](07-llm-rag-security.md#مسمومسازی-بازیابی) (`CP 4`) |
| **بند ۶.۳** | حمله گریز (`Evasion attack`) | [فصل ۵](05-model-artifact-supply-chain.md#حداقل-الزامات-تابآوری-خصمانه) · [فصل ۱۲ ART](12-threat-control-tools-map.md#l2-آزمون-خصمانه-مدل-کلاسیک-art) (`CP 7`) |
| **بند ۶.۴ و ۶.۶** | استنتاج عضویت (`6.4`) و وارونه‌سازی مدل (`6.6`) | [فصل ۴ حریم خصوصی](04-data-security-privacy.md#حریم-خصوصی-تفاضلی-differential-privacy) · [فصل ۱۲ ممیزی حریم خصوصی](12-threat-control-tools-map.md#l2-ممیزی-حریم-خصوصی-مدل) |
| **بند ۶.۵** | نشت / استخراج مدل (`Model exfiltration / extraction`) | [فصل ۵](05-model-artifact-supply-chain.md#مسیرهای-سرقت-و-استخراج-مدل) · [فصل ۱۰](10-monitoring-soc-ir.md) |
| **بند ۶.۷** | مسمومیت مستقیم مدل (وزن‌ها/پارامترها/آرتیفکت‌ها) | [فصل ۵](05-model-artifact-supply-chain.md#ریسک-فرمتهای-ناامن) · [فصل ۶](06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou) (`CP 2, CP 8↔CP 9`) |
| **بند ۶.۸** | خروجی حساس مدل | [فصل ۴](04-data-security-privacy.md) · [فصل ۷ KV/خروجی](07-llm-rag-security.md#امنیت-kv-cache) · [فصل ۱۰](10-monitoring-soc-ir.md) |
| **بند ۶.۹ و ۶.۱۰** | تزریق پرامپت (`6.9`) و خروجی حاوی حملات تزریق (`6.10`) | [فصل ۷](07-llm-rag-security.md#دفاعهای-تزریق-پرامپت-از-فیلترها-تا-معماری) · [فصل ۸](08-agentic-ai-security.md#تزریق-از-طریق-خروجی-ابزار-tool-output-injection) |
| **بند ۶.۱۱ (`6.11.2–6.11.4`)** | محدودیت‌های داده، حاکمیت رفتار ناخواسته، حداقل امتیاز ایجنت و منشأ هوش مصنوعی | [فصل ۴](04-data-security-privacy.md) · [فصل ۵ AI-BOM](05-model-artifact-supply-chain.md#sbom-و-ai-bom) · [فصل ۸ Intent Gate](08-agentic-ai-security.md#دروازه-قصد-intent-gate) |
| **بند ۷ (`7.1–7.9`)** | تعاملات/تعارض‌های کاهش ریسک، تداوم چرخه عمر، سخت‌سازی توسعه، لاگ‌گیری، محدودسازی نرخ (`Throttling`) | [فصل ۴ بده‌بستان‌های DP](04-data-security-privacy.md#حریم-خصوصی-تفاضلی-differential-privacy) · [فصل ۶](06-pipeline.md) · [فصل ۱۰](10-monitoring-soc-ir.md) |
| **پیوست‌های A، B و C** | نگاشت چرخه عمر (`A`)، گونه‌های هوش مصنوعی حملات مرسوم (`B`)، یادگیری ماشین فدرال/توزیع‌شده (`C`) | [فصل ۵ فدرال](05-model-artifact-supply-chain.md#یادگیری-فدرال) · [فصل ۱۲](12-threat-control-tools-map.md) · [فصل ۱۳](13-case-studies.md) |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- **ISO/IEC 27090:2026**: بندهای ۵ تا ۷ و پیوست‌های A تا C (https://www.iso.org/standard/27090.html)
- OWASP AI Exchange: همراه باز مشارکت‌کنندگان و پیاده‌سازی (https://owaspai.org/)

**راهنمای پیاده‌سازی (این راهنما)**
- [فصل ۱ — رابطه با ISO/IEC 27090:2026](01-intro.md#رابطه-با-isoiec-270902026) · [فصل ۱۱ — حاکمیت و بسته شواهد](11-governance-evidence.md)

## قرارداد ردیابی و نگاشت منابع

این پروژه به‌روشنی **استانداردها و پژوهش‌های بیرونی** را از **مدل مرجع، معماری کنترل و آرتیفکت‌های اجرایی خودش** جدا می‌کند. بلوک‌های **`مراجع / نگاشت منابع` (`References / Source mapping`)** در هر بخش، این مرز را برای بازبینی‌های مهندسی، ممیزی‌ها و ارجاعات بیرونی شفاف می‌کنند.

| نوع | معنا | نحوه نمایش |
|---|---|---|
| **چارچوب‌ها و استانداردها** | رده‌بندی‌ها، قوانین یا استانداردهای بیرونی (`OWASP`, `MITRE ATLAS`, `NIST AI RMF`, `NIST IR 8596`, `ISO/IEC 42001`, `OpenSSF`, `CSA MAESTRO/AARM`, `EU AI Act`) که به این مدل نگاشت شده‌اند | ذکرشده همراه با شناسه یا پیوند پایدار (`Permalink`) |
| **راهنمای پیاده‌سازی (این راهنما)** | سازه‌های اصیل **مدل مرجع MLSecOps**: نقاط کنترل چرخه عمر (`CP 1–10`)، اتصال پذیرش `CP8↔CP9`، اسکیمای `Evidence Pack`، سیاست‌های `OPA/Rego`، طرح‌های اولیه `Secure-by-Design` (`E.7`) و پلی‌بوک‌ها | تعریف‌شده به‌عنوان معماری کنترل این مدل (نه متن استاندارد بیرونی) |
| **در حال ظهور / پژوهشی** | تهدیدات یا راهکارهای کاهش ریسک در مرحله پژوهش (برای مثال `CaMeL`, `FIDES`, `KV-Cloak`, `VReparo`, `SHADE-Arena`) | ارجاع به مقاله/پیش‌چاپ + یادداشت بلوغ |
| **یادداشت‌های عملیاتی و محدوده** | آستانه‌های نمونه، نکات کالیبراسیون SLO، یا مرزهای عدم صدور گواهینامه / عدم تأیید رسمی | یادداشت عملیاتی مختصر در صورت نیاز |

### الگوی بلوک مرجع

هر بخش اصلی می‌تواند با این الگو پایان یابد:

```markdown
### References / Source mapping

**Frameworks and standards**
- OWASP LLM Top 10 (2025): LLM01
- MITRE ATLAS: AML.T0051
- NIST AI RMF: Map / Measure
- ISO/IEC 42001: (relevant clause, when applicable)

**Implementation guidance (this guide)**
- [Lifecycle control points](06-pipeline.md#lifecycle-control-points) (Chapter 6)

**Emerging / research** *(if applicable)*
- Author et al. (year). *Title*. venue/URL — *emerging / not standardized*

**Operational & scope notes** *(if applicable)*
- *Thresholds and tool examples should be calibrated to your threat model and environment.*
```

**وضعیت استقرار الگو:** تمام فصل‌ها (۱ تا ۱۷) در بخش‌های اصلی `##` خود دارای بلوک‌های `مراجع / نگاشت منابع` هستند که به‌وضوح نگاشت‌های استانداردهای بیرونی را از مدل مرجع و آرتیفکت‌های خود این پروژه متمایز می‌کنند. بخش [مراجع](#مراجع) در سطح فصل در ادامه، به‌عنوان کتاب‌شناسی اصلی عمل می‌کند.

## مراجع

### چارچوب‌ها و استانداردها

- **ISO/IEC 27090:2026**. *Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems* (ISO/IEC JTC 1/SC 27، استاندارد راهنمای فنی اصلی امنیت سایبری هوش مصنوعی). https://www.iso.org/standard/27090.html
- ISO/IEC 42001:2023. *Artificial Intelligence — Management System*.
- ISO/IEC 23894:2023. *Artificial Intelligence — Guidance on Risk Management*.
- OpenSSF (۲۰۲۵). *Visualizing Secure MLOps (MLSecOps) Whitepaper*. https://openssf.org/blog/2025/08/05/visualizing-secure-mlops-mlsecops-a-practical-guide-for-building-robust-ai-ml-pipeline-security/ · PDF: https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf
- NIST (۲۰۲۳). *AI Risk Management Framework (AI RMF 1.0)*. https://www.nist.gov/itl/ai-risk-management-framework
- NIST (۲۰۲۴). *Generative AI Profile (NIST-AI-600-1)*.
- NIST (۲۰۲۵). *Cybersecurity Framework Profile for Artificial Intelligence (Cyber AI Profile)*, NIST IR 8596 iprd (پیش‌نویس اولیه). https://doi.org/10.6028/NIST.IR.8596.iprd — https://csrc.nist.gov/pubs/ir/8596/iprd
- NIST (۲۰۲۴). *Transition to Post-Quantum Cryptography Standards*, NIST IR 8547 ipd. https://csrc.nist.gov/pubs/ir/8547/ipd
- NIST. *Cybersecurity Framework (CSF) 2.0*. https://www.nist.gov/cyberframework
- European Union (۲۰۲۴). *EU AI Act*. https://artificialintelligenceact.eu/
- Cloud Security Alliance (۲۰۲۵). *MAESTRO — Multi-Agent Environment Security Framework*.
- Cloud Security Alliance. *AARM — Autonomous Action Runtime Management*. https://aarm.dev/

### رده‌بندی تهدیدات و راهنماهای امنیتی

- OWASP (۲۰۲۴–۲۰۲۵). *AI Exchange* — چارچوب جامع امنیت و حریم خصوصی هوش مصنوعی. https://owaspai.org/
- OWASP (۲۰۲۵). *Top 10 for LLM Applications (2025)*. https://owasp.org/www-project-top-10-for-large-language-model-applications/
- OWASP. *Top 10 for Agentic Applications* / *Agentic Security Initiative*.
- OWASP. *Machine Learning Security Top 10* (وضعیت `draft`).
- OWASP. *Machine Learning Security Verification Standard (MLSVS)* (پروژه اینکیوبیتور: https://github.com/OWASP/www-project-mlsecops-verification-standard)، *LLM Verification Standard (LLMSVS)* (https://github.com/OWASP/www-project-llm-verification-standard)، و *AI Security Verification Standard (AISVS)* (`v1.01`، `1.02-dev` و `Appendix C: AI for Code Generation`: https://github.com/OWASP/AISVS).
- OWASP. *Non-Human Identities Top 10 (2025)*. https://owasp.org/projects/non-human-identities-top-10
- OWASP. *MCP Top 10* (۲۰۲۵). https://owasp.org/www-project-mcp-top-10/
- OWASP Cheat Sheet Series. *MCP Security*. https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
- Hou et al. (2025). *Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions*. arXiv:2503.23278
- Radosevich, B. & Halloran, J. T. (2025). *MCP Safety Audit: LLMs with the Model Context Protocol Allow Major Security Exploits*. arXiv:2504.03767
- Narajala, V. S. & Habler, I. (2025). *Enterprise-Grade Security for the Model Context Protocol (MCP): Frameworks and Mitigation Strategies*. arXiv:2504.08623
- e2b-dev. *awesome-mcp-gateways*. https://github.com/e2b-dev/awesome-mcp-gateways
- AIM-Intelligence. *awesome-mcp-security*. https://github.com/AIM-Intelligence/awesome-mcp-security
- Puliczek. *awesome-mcp-security* (جامعه). https://github.com/Puliczek/awesome-mcp-security
- SlowMist. *MCP Security Checklist*. https://github.com/slowmist/MCP-Security-Checklist
- razashariff. *mcps-audit* (اسکنر جامعه‌محور در حال ظهور). https://github.com/razashariff/mcps-audit — پیش‌نویس فردی مرتبط در IETF: https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/
- invariantlabs-ai. *mcp-scan* (Snyk Agent Scan). https://github.com/invariantlabs-ai/mcp-scan
- riseandignite. *MCP-Shield*. https://github.com/riseandignite/mcp-shield
- eqtylab. *MCP Guardian*. https://github.com/eqtylab/mcp-guardian
- StacklokLabs. *ToolHive*. https://github.com/StacklokLabs/toolhive
- harishsg993010. *Damn Vulnerable MCP Server*. https://github.com/harishsg993010/damn-vulnerable-MCP-server
- MITRE. *ATLAS — Adversarial Threat Landscape for AI Systems*. https://atlas.mitre.org/
- *AI Vulnerability Database (AVID)*. https://avidml.org/
- *AI Incident Database*. https://incidentdatabase.ai/

### ابزارها و پروژه‌های متن‌باز

- `Adversarial Robustness Toolbox (ART)` — آزمون خصمانه مدل‌های کلاسیک
- `Microsoft PyRIT` — تیم قرمز چندمرحله‌ای LLM
- `ModelScan` (Protect AI) — اسکن آرتیفکت مدل
- `Garak` (NVIDIA) — اسکنر آسیب‌پذیری LLM
- `Vigil`, `Promptfoo`, `Giskard` — آزمون و تیم قرمز LLM/RAG
- `NeMo Guardrails` (موتور ریل‌ها)، Meta `Llama Guard` (مدل تعدیل، اغلب به‌عنوان یک ریل NeMo)، Guardrails Hub `LlamaGuard7B` (اختیاری در سطح L0 — جایگزین NeMo نیست)، `Lakera Guard`, `Patronus AI` — زمان اجرا در L6؛ نه صرفاً CI

- `lintML` (NVIDIA)، `NB Defense` (Protect AI) — لینتر و اسکن نوت‌بوک/کد ML
- `Gitleaks`, `Trivy`, `Syft`, `Grype` — اسکن اسرار/SCA/SBOM
- `Checkov`, `tfsec`, `OPA`/`Conftest`, `Kyverno` — زیرساخت به‌عنوان کد (`IaC`) و سیاست به‌عنوان کد (`Policy-as-Code`)
- `Sigstore / Cosign / Rekor`, `sigstore/model-transparency` (`model-signing`), `SLSA`, `in-toto Attestation Framework v1` / `DSSE` (https://github.com/in-toto/attestation), `in-toto/witness` (https://github.com/in-toto/witness), `in-toto/archivista` (https://github.com/in-toto/archivista) — امضای مدل، مجموعه‌های گام DSSE و ذخیره‌سازی خصوصی گراف منشأ (`Provenance`)
- `CycloneDX 1.7 (ECMA-424)`, `cdxgen` (`aibom`), `OWASP AIBOM Generator`, `aisbom-cli` (https://github.com/Lab700xOrg/aisbom) — SBOM و ML-BOM/AI-BOM
- `Docker Model Runner` (https://docs.docker.com/ai/model-runner/) — اجراکننده محلی مدل بسته‌بندی‌شده با OCI (توسعه/CI)
- `agentgateway` (https://github.com/agentgateway/agentgateway), `mcp-firewall` (https://github.com/ressl/mcp-firewall), `ToTra` (https://github.com/SugaC-275/ToTra), `ThinkWatch` (https://github.com/ThinkWatchProject/ThinkWatch) — دروازه‌ها و پروکسی‌های AI/MCP
- `B-AVIBench` / `AVIBench` (https://github.com/zhanghao5201/B-AVIBench), `CircleGuardBench` (https://github.com/whitecircle/circle-guard-bench) — بنچمارک‌های ارزیابی چندوجهی (`Multimodal`) و گاردریل
- `AI-exploits` (Protect AI)، `AI-Infra-Guard` (Tencent)، `Agentic Security`, `PurpleLlama` (Meta)، `Mindgard CLI` — آزمون زیرساخت MLOps و ایجنت‌ها
- `PrivacyRaven` (Trail of Bits)، `ML Privacy Meter`, `TensorFlow Privacy`, `OpenDP` — ممیزی حریم خصوصی و حریم خصوصی تفاضلی (`Differential Privacy`)
- `huntr.com` — پلتفرم تخصصی شکار باگ (`Bug Bounty`) هوش مصنوعی/ML
- `awesome-MLSecOps`, `Awesome-LM-SSP`, `awesome-llm-security`, `awesome-llm-supply-chain-security` — فهرست‌های مرجع MLSecOps

### مقالات و گزارش‌های مرجع

- Wallace, E. et al. (2024). *The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*. arXiv:2404.13208. https://arxiv.org/abs/2404.13208
- Hines, K. et al. (2024). *Defending Against Indirect Prompt Injection Attacks With Spotlighting*. arXiv:2403.14720. https://arxiv.org/abs/2403.14720
- Willison, S. (2023). *The Dual LLM pattern for building AI assistants that can resist prompt injection*. https://simonwillison.net/2023/Apr/25/dual-llm-pattern/
- Debenedetti, E. et al. (2025). *Defeating Prompt Injections by Design* (CaMeL). arXiv:2503.18813. https://arxiv.org/abs/2503.18813
- Beurer-Kellner, L. et al. (2025). *Design Patterns for Securing LLM Agents against Prompt Injections*. arXiv:2506.08837. https://arxiv.org/abs/2506.08837
- Costa, M. et al. (2025). *Securing AI Agents with Information-Flow Control* (FIDES). arXiv:2505.23643. https://arxiv.org/abs/2505.23643
- Debenedetti, E. et al. (2024). *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*. arXiv:2406.13352. https://arxiv.org/abs/2406.13352
- Luo, Z. et al. (2026). *Shadow in the Cache: Unveiling and Mitigating Privacy Risks of KV-cache in LLM Inference* (KV-Cloak). NDSS 2026. https://arxiv.org/abs/2508.09442
- Wu, G. et al. (2025). *I Know What You Asked: Prompt Leakage via KV-Cache Sharing in Multi-Tenant LLM Serving* (PromptPeek). NDSS 2025. https://doi.org/10.14722/ndss.2025.241772
- *To Cache or Not to Cache: Understanding and Mitigating Safety Incompatibility in Cross-Model KV Cache Reuse* (VReparo, 2026). https://arxiv.org/abs/2610.15721
- Chan, B.J. et al. (2024). *Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks* (`CAG`). https://arxiv.org/abs/2412.15605
- Meeus, M. et al. (2025). *The Canary's Echo: Auditing Privacy Risks of LLM-Generated Synthetic Text* (ICML 2025). https://arxiv.org/abs/2502.14921
- *SHADE-Arena: Evaluating Subtle Sabotage and Monitoring Evasion in LLM Agents* (2025). https://arxiv.org/abs/2506.15740
- Zhang, H. et al. (2024). *B-AVIBench: Evaluating Robustness of LVLMs on Black-box Adversarial Visual-Instructions*. https://arxiv.org/abs/2403.09346
- Sharif, R. *MCPS: Cryptographic Security Layer for the Model Context Protocol* (پیش‌نویس اینترنتی فردی IETF). https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/
- Shumailov, I. et al. (2023). *The Curse of Recursion: Training on Generated Data Makes Models Forget* (Model Collapse).
- Greshake, K. et al. (2023). *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*.
- Zou, W. et al. (2024). *PoisonedRAG: Knowledge Poisoning Attacks to RAG*.
- Goodfellow, I. et al. (2015). *Explaining and Harnessing Adversarial Examples* (FGSM).
- Carlini, N. & Wagner, D. (2017). *Towards Evaluating the Robustness of Neural Networks*.
- Trail of Bits (2024). *LeftoverLocals (CVE-2023-4969)*. https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/
- HiddenLayer. *SILENT SABOTAGE* — سوءاستفاده از ربات تبدیل Pickle به SafeTensors. https://hiddenlayer.com/research/silent-sabotage/
- HiddenLayer (2024). *NOT SO CLEAR: How MLOps Solutions Can Muddy the Waters of Your Supply Chain* (ClearML). https://www.hiddenlayer.com/innovation-hub (هشدارهای امنیتی: https://nvd.nist.gov/vuln/detail/CVE-2024-24590)
- Mithril Security (2023). *PoisonGPT*. https://blog.mithrilsecurity.io/ · https://github.com/mithril-security
- Röttger, P. et al. (2024). *Safety-Tuned LLMs Are Not Safer* (رد بیش از حد و بده‌بستان‌های ایمنی).
- Sigstore Blog (2025). *Practical Model Signing with Sigstore — model-transparency v1.0*.
- Cohen, S. et al. (2024). *Here Comes the AI Worm (Morris II): Zero-click Worms Targeting GenAI-Powered Applications*.
- Spracklen, J. et al. (2024). *We Have a Package for You: Package Hallucinations by Code-Generating LLMs (Slopsquatting)*.
- ZJU-SEC. *TensorAbuse — Transforming AI Models into Malware by Abusing TensorFlow APIs*.
- Li, Y. et al. (2024). *BadEdit: Backdooring Large Language Models by Model Editing*.
- Xiang, Z. et al. (2024). *BadChain: Backdoor Chain-of-Thought Prompting for LLMs*.
- Morris, J. X. et al. (2023). *Text Embeddings Reveal (Almost) As Much As Text* (Embedding Inversion).
- Rando, J. & Tramèr, F. (2024). *Universal Jailbreak Backdoors from Poisoned Human Feedback*.

> یادداشت درباره `AISecOps`: اصطلاح `AISecOps` (برای مثال در NSFOCUS (۲۰۲۳)، *AISecOps Whitepaper*) به «استفاده از هوش مصنوعی در عملیات امنیتی/SOC» اشاره دارد و حوزه‌ای مجزا از این راهنما است؛ این منبع تنها برای تمایز مفهومی در فصل ۱ ذکر شده است.

## پیوست: ادعاها و شواهد

این پیوست ادعاهای کلیدی در راهنما را به مراجع قابل راستی‌آزمایی نگاشت می‌کند:

| موضوع / ادعا | مرجع پیشنهادی |
|---|---|
| `Model Collapse` | Shumailov et al., *The Curse of Recursion* (۲۰۲۳) |
| `Indirect / Tool-mediated Injection` | Greshake et al., *Not what you've signed up for* (۲۰۲۳) |
| `RAG / Retrieval Poisoning` | Zou et al., *PoisonedRAG* (۲۰۲۴)؛ `OWASP LLM04` (مسمومیت پیکره RAG) |
| `Adversarial Evasion` | Goodfellow et al. (۲۰۱۵)؛ Carlini & Wagner (۲۰۱۷)؛ `MITRE ATLAS AML.T0015` |
| `Overrefusal` | Röttger et al., *Safety-Tuned LLMs Are Not Safer* (۲۰۲۴)؛ تنظیم آستانه عملیاتی (دسته‌بندی OWASP Top 10 نیست) |
| `Agentic Threats` / `Tool Misuse` | `OWASP Top 10 for Agentic Applications`؛ CSA `MAESTRO` |
| `System Prompt Leakage` / `LLM07` | `OWASP Top 10 for LLM Applications (2025)` |
| `Vector & Embedding Weaknesses` / `LLM08` | `OWASP Top 10 for LLM Applications (2025)` |
| `LeftoverLocals` (نشت حافظه GPU) | Trail of Bits, `CVE-2023-4969` (۲۰۲۴)؛ https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/ |
| مدل‌های ناامن HuggingFace (Pickle RCE) | ReversingLabs / Protect AI `ModelScan` (۲۰۲۵)؛ https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face |
| `AI Worm / Zero-click` | Cohen et al., *Here Comes the AI Worm (Morris II)* (۲۰۲۴) |
| `Models-as-Malware` | ZJU-SEC, *TensorAbuse* |
| `Package Hallucination` | Spracklen et al., *We Have a Package for You* (۲۰۲۴) |
| `Embedding Inversion` | Morris et al., *Text Embeddings Reveal (Almost) As Much As Text* (۲۰۲۳) |
| نشت متن مصنوعی (`The Canary's Echo`) | Meeus et al. (ICML 2025)؛ https://arxiv.org/abs/2502.14921 |
| استفاده مجدد بین‌مدلی KV (`VReparo`) | https://arxiv.org/abs/2610.15721 (پژوهش در حال ظهور) |
| `Advanced Backdoors (RLHF/CoT/Edit)` | Rando & Tramèr (۲۰۲۴)، Xiang et al. (۲۰۲۴)، Li et al. (۲۰۲۴) |
| `SILENT SABOTAGE / ClearML` | پژوهش HiddenLayer؛ https://hiddenlayer.com/research/silent-sabotage/ ؛ https://www.hiddenlayer.com/innovation-hub (CVE-2024-24590) |
| نمایش زنجیره تأمین `PoisonGPT` | Mithril Security, *PoisonGPT* (۲۰۲۳)؛ https://blog.mithrilsecurity.io/ · https://github.com/mithril-security |
| الگوی افشای کلید API ایجنت | ضدالگوی طراحی (نمونه)؛ فصل ۱۳ را ببینید |
| چرخه عمر ۹ مرحله‌ای MLOps و موضوعات کنترلی | وایت‌پیپر OpenSSF *Visualizing Secure MLOps* (۲۰۲۵) |
| هوش مصنوعی سایه (الگوی سامسونگ) | مطالعه موردی فصل ۱۳؛ مراجع هوش مصنوعی سایه CTAIO / Proofpoint در فصل ۱۱ |
| آزمایشگاه امنیت MCP | آزمایشگاه تیم قرمز MCP در فصل ۱۳؛ OWASP MCP Top 10 (۲۰۲۵)؛ `mcps-audit`، Agent Scan |
| آسیب‌پذیری‌های RCE سریال‌زدایی BentoML / LangChain | CVE-2025-27520 (BentoML, GHSA-33xw-247w-6hmc)؛ CVE-2025-68664 (LangChain core, GHSA-c67j-w6g6-q2cm) |
| خط مبنای MLSecOps کوبرنتیز | فصل ۱۶ (الگوها + مراجع بالادستی؛ مانیفست‌های کلاستر خارج از مخزن باقی می‌مانند) |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- منابع اصلی ذکرشده در [مراجع](#مراجع) (همین فصل)؛ نشانی‌های CVE/NVD و پژوهش‌های فروشندگان در ردیف‌های جدول

**راهنمای پیاده‌سازی (این راهنما)**
- [مطالعات موردی](13-case-studies.md) (فصل ۱۳) برای برچسب‌های رخداد؛ ادعاهای هر فصل به کنترل‌های چرخه عمر در فصل‌های ۵ تا ۱۱ نگاشت می‌شوند

## راهنمای نمودارهای Mermaid

نمودارها در `chapters-en/` به‌صورت **منبع Mermaid** (قابل ویرایش) همراه با **PNG** (پشتیبان GitHub / Word / PDF) عرضه می‌شوند. فایل‌های اصلی Mermaid در `assets/diagrams/source/*.mmd` قرار دارند.

- **GitHub / MkDocs:** وقتی نمایشگر پشتیبانی کند، بلوک‌های Mermaid رندر می‌شوند؛ فایل‌های PNG برای اطمینان‌پذیری زیر هر نمودار باقی می‌مانند.
- **نمونه‌های A–D پیوست E (`_10`–`_21`):** نمودارهای SVG-محور (طراحی‌شده به‌صورت دستی)؛ فقط PNG — بدون منبع Mermaid.
- **بازتولید PNGها:** `assets/diagrams/source/*.mmd` را ویرایش کنید، سپس `python scripts/build-docx.py --render-mermaid` را اجرا نمایید.

نمایشگر داخلی Mermaid در گیت‌هاب هنوز ممکن است روی برخی نمودارهای پیچیده `flowchart LR` خطا بدهد؛ بنابراین تصویر PNG را به‌عنوان پشتیبان پایدار نگه دارید.

### مراجع / نگاشت منابع

**راهنمای پیاده‌سازی (این راهنما)**
- فایل‌های نمودار: `assets/diagrams/`؛ منبع Mermaid: `assets/diagrams/source/*.mmd`

**یادداشت‌های عملیاتی و محدوده**
- *انتشار همراه با PNG یک تصمیم در گردش کار نگهدارندگان است — نه یک استاندارد امنیتی.*

## نسخه GitHub

**انتشار فعلی:** v2.0.0 (2026-11-27). [CHANGELOG.md](../i18n/fa/CHANGELOG.md) و [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.0) را ببینید.

این راهنما به‌صورت Markdown در [مخزن MLSecOps](https://github.com/MHaghighian/MLSecOps) نگهداری می‌شود. اصطلاحات فنی در جاهایی که به خوانایی سریع کمک کند از قالب‌بندی `inline code` استفاده می‌کنند.

### مراجع / نگاشت منابع

**راهنمای پیاده‌سازی (این راهنما)**
- [نسخه GitHub](#نسخه-github) (همین بخش)؛ README مخزن و `CHANGELOG.md` برای فراداده انتشار

## جمع‌بندی نهایی

امنیت هوش مصنوعی با یک ابزار تکی، یک پرامپت امن یا یک آزمون ساده حل نمی‌شود. امنیت تنها زمانی قابل دفاع است که داده، مدل، زنجیره تأمین، تصمیم‌های چرخه عمر، زمان اجرا و عملیات امنیتی به‌صورت یک جریان واحد و ممیزی‌پذیر دیده شوند.

### دستاورد این راهنما

این پروژه در کنار نگاشت متقابل با **ISO/IEC 27090:2026**، ISO/IEC 42001، OpenSSF، NIST، CSA و چارچوب‌های OWASP، یک **مدل مرجع و معماری کنترل مستقل MLSecOps** تعریف می‌کند که در سراسر راهنما، `schemas/`، `policies/` و پیوست E پیاده‌سازی شده است:

1. **ده نقطه کنترل چرخه عمر (`CP 1–10`)** از آغاز تغییر تا پایش و SOC.
2. **جداسازی صریح** گام‌های تولیدکننده شواهد از **تصمیم‌های مسدودکننده انتشار** (`CP 4, 7, 8`؛ `CP 7` در سطح ۲+ مسدودکننده است) و یک **نقطه بررسی یکپارچگی/پذیرش سخت‌گیرانه CP 9** متصل به هش (Digest) تأییدشده CP 8.
3. **`Evidence Pack` ماشین‌خوان** ([`schemas/`](../schemas/fa/README.md)) بسته‌بندی‌شده در پاکت‌های تأییدیه رمزنگاری‌شده `in-toto` v1 ([`schemas/mlsecops-attestation.v1.schema.json`](../schemas/mlsecops-attestation.v1.schema.json))، همراه با **نمونه‌های پذیرش اجرایی OPA/Conftest** ([`policies/`](../policies/fa/README.md)).
4. **طرح‌های اولیه `Secure-by-Design`** ([پیوست E.7](17-appendix-e-implementation-reference.md#e7-مثالهای-عملی-امنیت-در-طراحی-secure-by-design-worked-examples)) و کارت‌های کلاستر توزیع‌شده (`E.1.8`) که مدل‌سازی تهدید، مهار زمان اجرا، SOC و حاکمیت را سرتاسری به هم متصل می‌کنند.
5. **انطباق‌پذیری اجرایی و ارزیابی کنترل‌شده:** نمایه رسمی انطباق `MLS-*` (سطوح ۱ تا ۳) همراه با جداول تطبیق سطح بند به `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`، مدل ۷ لایه‌ای `CSA MAESTRO`، `MITRE ATLAS`، `ISO/IEC 42001` و `NIST AI RMF` ([`references/STANDARDS-ALIGNMENT.md`](../references/fa/STANDARDS-ALIGNMENT.md)) در کنار بنچمارک‌های کنترل‌شده تکرارپذیر ([`references/EVALUATION-BENCHMARK.md`](../references/fa/EVALUATION-BENCHMARK.md)).

تیم‌هایی که در محیط تولید پیاده‌سازی می‌کنند باید به [پیوست E: مرجع پیاده‌سازی](17-appendix-e-implementation-reference.md) (کارت‌های معماری، ماتریس تصمیم، الگوها، پلی‌بوک‌ها، ماتریس جامع کنترل و معماری‌های عملی) مراجعه کنند.

با جداسازی مدیریت ریسک (`Risk Management`) از مدل‌سازی تهدید (`Threat Modeling`)، نقاط کنترل چرخه عمر، اطمینان‌پذیری قابل اندازه‌گیری (`Measurable assurance`)، کنترل‌های زمان اجرا و بسته شواهد (`Evidence Pack`)، سازمان‌ها می‌توانند مدل‌ها را با امنیت و قابلیت دفاع ممیزی‌پذیر در محیط تولید مستقر کنند.

سازمان‌هایی که رویه‌های این مدل مرجع را به کار می‌گیرند می‌توانند **ممیزی‌پذیری و دفاع‌پذیری** استقرارهای هوش مصنوعی خود در محیط تولید را ارتقا دهند. این مدل مکمل استانداردهای بیرونی (OpenSSF، OWASP، NIST، ISO و مشاوره حقوقی) است و گواهینامه مقرراتی یا جایگزین مشاوره حقوقی محسوب نمی‌شود.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- **ISO/IEC 27090:2026** (استاندارد اصلی امنیت سایبری هوش مصنوعی — بندهای ۵ تا ۷ و پیوست‌های A تا C)
- ISO/IEC 42001
- وایت‌پیپر OpenSSF MLSecOps (۲۰۲۵)
- NIST AI RMF
- OWASP LLM Top 10 (۲۰۲۵) و OWASP AI Exchange

**راهنمای پیاده‌سازی (این راهنما)**
- [دستاورد این راهنما](#دستاورد-این-راهنما) (همین بخش)
- [پیوست E: مرجع پیاده‌سازی](17-appendix-e-implementation-reference.md) (فصل ۱۷)
- [`schemas/`](../schemas/fa/README.md) · [`policies/`](../policies/fa/README.md)
