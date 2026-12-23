# فصل ۱۲: نگاشت تهدید، کنترل و ابزار

## هدف نگاشت

نگاشت تهدید، کنترل و قابلیت به تیم‌ها نشان می‌دهد برای هر ریسک چه کنترلی لازم است و چه ابزارهایی می‌توانند آن را پیاده کنند. ابزارهای نام‌برده‌شده در این فصل صرفاً جهت آشنایی و نمونه (نه تأییدیهٔ رسمی) آورده شده‌اند، ممکن است با گذر زمان تغییر کنند و پیش از استفاده در تصمیم‌های انتشار باید در محیط خودتان اعتبارسنجی شوند.

**برچسب‌های بلوغ** (فقط برای آشنایی با وضعیت ابزارها — نه رتبه‌بندی فروشندگان):

| برچسب | معنا |
|---|---|
| **`Mature / بالغ`** | ابزار پرکاربرد و شناخته‌شده که توسط یک سازمان معتبر نگهداری می‌شود؛ همچنان باید در محیط خودتان اعتبارسنجی شود |
| **`Emerging / نوظهور`** | ابزار جامعه‌محور مفید یا محصول تازه؛ پیش از استفاده به‌عنوان مبنای محیط تولید نیازمند بررسی امنیتی و معماری است |
| **`Research / پژوهشی`** | آموزشی، اثبات مفهوم (`PoC`) یا چارچوب آزمایشگاهی — به‌تنهایی یک کنترل محیط تولید محسوب نمی‌شود |

وقتی نمونه‌های `Mature / بالغ` و `Emerging / نوظهور` در یک جدول کنار هم می‌آیند، سطح اعتماد یکسانی برای آن‌ها در نظر نگیرید.

> **نکتهٔ مطالعه:** بخش‌های [نگاشت اصلی](#نگاشت-اصلی) و [معماری لایه‌ای ابزارها](#معماری-لایهای-ابزارها) مرجع اصلی برای مدل‌سازی تهدید هستند. نمونه‌های دقیق CLI در [پیوست زیر](#پیوست-مرجع-اطلاعرسان-دستورات-ابزارها) اختیاری‌اند؛ اگر در حال پیاده‌سازی جمع‌آوری شواهد نیستید، می‌توانید فعلاً از آن‌ها عبور کنید.

برای تعاریف رسمی بین‌المللی تهدیدها و راهکارهای کاهش ریسک هوش مصنوعی، ابتدا با **ISO/IEC 27090:2026** (بندهای `5–7` و `Annexes A–C`) هم‌راستا شوید. برای جزئیات جامعه‌محورتر، از سند مکمل آن یعنی [جدول تناوبی OWASP AI Exchange](https://owaspai.org/go/periodictable/) استفاده کنید. این فصل تهدیدها را به **مراحل چرخهٔ عمر MLOps**، لایه‌های ابزار و نقاط کنترل فصل ۶ نگاشت می‌کند و هیچ‌یک از دو کاتالوگ بالا را عیناً بازنویسی نمی‌کند.

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- **ISO/IEC 27090:2026**: بندهای ۶–۷ و پیوست A (موارد نقض امنیتی هوش مصنوعی، راهکارهای کاهش ریسک و نگاشت چرخهٔ عمر)
- [OWASP AI Exchange — جدول تناوبی امنیت هوش مصنوعی](https://owaspai.org/go/periodictable/) و [ماتریس امنیت هوش مصنوعی](https://owaspai.org/go/aisecuritymatrix/) (سند مکمل متن‌باز)

**راهنمای پیاده‌سازی (این راهنما)**
- [رده‌بندی مسموم‌سازی](05-model-artifact-supply-chain.md#ردهبندی-مسمومسازی-در-طول-چرخه-حیات) (فصل ۵)
- [نقاط کنترل چرخه عمر](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)

## نگاشت اصلی

| تهدید | کنترل | نمونه قابلیت / ابزارهای نمونه (صرفاً جهت آشنایی و نه تأییدیهٔ رسمی) |
| --- | --- | --- |
| `Data Poisoning` (مسموم‌سازی داده) | اعتبارسنجی داده، ردیابی منشأ داده (`lineage`)، تشخیص ناهنجاری | `Great Expectations` *(Mature / بالغ)*، `Evidently` *(Mature / بالغ)* |
| نشت `PII` | شناسایی و ماسک‌کردن (`masking`) داده‌های حساس | `Presidio` *(Mature / بالغ)*، `DLP` سازمانی *(Mature / بالغ)* |
| مدل مسموم‌شده | اسکن آرتیفکت و آزمون بک‌دور/درب پشتی (`backdoor`) | `ModelScan` *(Mature / بالغ)*، آزمون داخلی |
| وابستگی آسیب‌پذیر | `SCA` و اسکن کانتینر | `Trivy` *(Mature / بالغ)*، `Syft` *(Mature / بالغ)*، `Grype` *(Mature / بالغ)* |
| اسرار (`Secret`) در کد یا نوت‌بوک | اسکن اسرار (`Secret scanning`) | `Gitleaks` *(Mature / بالغ)*، `TruffleHog` *(Mature / بالغ)* |
| `Prompt Injection` (تزریق پرامپت) | دروازه (`Gateway`) + جداسازی در سطح طراحی + تیم قرمز (نه صرفاً فیلترها) | دروازهٔ داخلی؛ `Promptfoo` *(Mature / بالغ)*؛ `Garak` *(Mature / بالغ)*؛ ببینید: [دفاع‌های طراحی فصل ۷](07-llm-rag-security.md#دفاعهای-تزریق-پرامپت-از-فیلترها-تا-معماری) |
| `RAG Poisoning` (مسموم‌سازی RAG) | کنترل ACL در دریافت داده (`Ingest`) و بازیابی | بازبینی دریافت، موتور سیاست، بازیاب دارای کنترل دسترسی |
| `Tool Abuse` (سوءاستفاده از ابزار) | دروازهٔ نیت (`Intent gate`) و دسترسی محدودشده (`scoped access`) | موتور سیاست، IAM |
| `Memory Poisoning` (مسموم‌سازی حافظه) | پاک‌سازی (`Sanitization`)، TTL و منشأ/اصالت (`provenance`) | دروازهٔ حافظهٔ داخلی |
| نشت در زمان اجرا | تله‌متری و DLP خروجی | `SIEM`، `DLP`، `AI Gateway` |
| `Gradient Leakage` (فدرال) | تجمیع امن (`Secure aggregation`)، DP | `TensorFlow Privacy` *(Mature / بالغ)*، `OpenDP` *(Mature / بالغ)* |
| حمله به امنیت ML (IDS/بدافزار) | مقاومت خصمانه (`Adversarial robustness`) در مدل تشخیص | `ART` *(Mature / بالغ)*، بازآموزی (`retraining`) |
| تزریق چندوجهی (`Multimodal`) | پالایش OCR و صوت | دروازهٔ چندوجهی (`Multimodal gateway`) |
| کلید API برای LLM | دروازهٔ پروکسی، کلید قطع اضطراری (`kill switch`) | HashiCorp `Vault` *(Mature / بالغ)*، سرویس مدیریت اسرار ابری، پروکسی API داخلی |
| بدافزار هوش مصنوعی خودکار | پایش رفتار عامل (`Agent`)، اجرا در محیط ایزوله (`sandboxing`)، محدودسازی زمان اجرا | AI Gateway، پایش عامل (`Agent Monitoring`) |
| گسترش و انتشار کرم هوش مصنوعی *(Emerging / نوظهور)* | تشخیص انتشار، ایزوله‌سازی، مرزهای اعتماد | پایش زمان اجرا، EDR/XDR؛ نزدیک‌ترین تکنیک ATLAS برابر `AML.T0061` (خودتکثیری پرامپت LLM) با الگوهای `AML.T0070` / `AML.T0080` است |
| شناسایی مبتنی بر هوش مصنوعی | پایش کشف دارایی، مدیریت سطح حمله | ابزارهای ASM، تحلیل‌های SIEM |
| تولید خودکار اکسپلویت | هوش تهدید آسیب‌پذیری، تشخیص اکسپلویت | پلتفرم هوش تهدید (`Threat Intelligence`) |
| حرکت جانبی مبتنی بر هوش مصنوعی | کمترین سطح دسترسی، بخش‌بندی، مجوزدهی عامل | IAM، موتور سیاست (`Policy Engine`) |
| ربودن توان پردازشی (`Compute Hijacking`) | پایش بار کاری GPU، تشخیص ناهنجاری منابع | تله‌متری GPU، پایش زیرساخت |
| مسموم‌سازی ابزار MCP | دروازه؛ قفل‌کردن/پین‌کردن (`Pin`) اسکیما؛ اسکن ایستا + میزبان | `mcp-scan` / Snyk Agent Scan *(Mature / بالغ)*؛ `mcps-audit` *(Emerging / نوظهور)*؛ MCP-Shield *(Emerging / نوظهور)* |
| سرور MCP سایه (`MCP09`) | فهرست مجاز IDE؛ رجیستری؛ برنامهٔ Shadow AI | فصل ۱۱، دروازهٔ MCP سازمانی |
| حملهٔ Rug Pull / تغییر ناگهانی اسکیمای MCP | قفل‌کردن/پین‌کردن (`Pin`) هش روی `tools/list`؛ دریافت تأیید مجدد هنگام تغییر | دروازه + اسکن CI |
| افشای توکن MCP | OAuth کوتاه‌عمر؛ نبود اسرار (`Secrets`) در `mcp.json` | Vault *(Mature / بالغ)*؛ ThinkWatch *(Emerging / نوظهور)*؛ دروازه |
| ماندگاری عامل (`Agent Persistence`) | اعتبارسنجی حافظه، کنترل نشست (`session`) | دروازهٔ عامل، لایهٔ امنیت حافظه |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- OWASP LLM Top 10 (2025): `LLM01`، `LLM02`، `LLM03`
- OWASP MCP Top 10: `MCP01`-`MCP09`
- MITRE ATLAS: نگاشت متقابل تکنیک‌ها در [نگاشت MITRE ATLAS](#نگاشت-mitre-atlas)
- OWASP AI Exchange: [ماتریس امنیت هوش مصنوعی](https://owaspai.org/go/aisecuritymatrix/)

**راهنمای پیاده‌سازی (این راهنما)**
- [کارت مرجع تهدید پیوست A](15-conclusion-appendix.md#پیوست-a-کارت-مرجع-تهدید-کنترل-و-ابزار) (فصل ۱۵)
- [نقاط کنترل چرخه عمر](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)

## لایه‌های ابزار

```mermaid
flowchart TB
    L1[L1 Data Controls] --> L2[L2 Scanning and Validation]
    L2 --> L3[L3 Supply Chain Security]
    L3 --> L4[L4 Policy as Code]
    L4 --> L5[L5 Registry and Signing]
    L5 --> L6[L6 Runtime Guardrails]
    L6 --> L7[L7 Observability and SOC]
```

![](../assets/diagrams/12-threat-control-tools-map_01.png)

*شکل - معماری لایه‌ای ابزار (L1-L7) شامل کنترل داده و آزمایش، اسکن امنیتی، زنجیرهٔ تأمین، سیاست به‌عنوان کد، رجیستری، گاردریل‌های زمان اجرا و SOC.*

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر OpenSSF MLSecOps (2025): معماری امنیتی لایه‌ای
- NIST AI RMF: کارکرد Map (جایگذاری کنترل‌ها در سراسر چرخهٔ عمر)

**راهنمای پیاده‌سازی (این راهنما)**
- [معماری لایه‌ای ابزارها](#معماری-لایهای-ابزارها)
- [قابلیت‌ها بر اساس حوزه چرخه عمر](#قابلیتها-بر-اساس-حوزه-چرخه-عمر)

## قابلیت‌ها بر اساس حوزه چرخه عمر

| حوزهٔ چرخهٔ عمر | قابلیت کنترلی | نمونه پیاده‌سازی |
| --- | --- | --- |
| دریافت داده (`Data ingestion`) | اسکیما، PII، کیفیت | `Great Expectations`، `Presidio` |
| کد و نوت‌بوک | اسکن اسرار و وابستگی | `Gitleaks`، `Trivy`، `NB Defense` |
| مدل | اسکن آرتیفکت، آزمون خصمانه | `ModelScan`، `ART` |
| زنجیرهٔ تأمین | `SBOM` و امضا | `Syft`، `CycloneDX`، `Cosign` |
| تصمیم‌های انتشار | سیاست به‌عنوان کد (`Policy-as-code`) | `OPA`، `Conftest`، موتور سیاست داخلی |
| زمان اجرا (`Runtime`) | گاردریل و دروازه | `NeMo Guardrails` = موتور اعمال ریل‌ها (`rails engine`)؛ Meta `Llama Guard` = مدل پالایش محتوا (معمولاً به‌عنوان یکی از ریل‌های NeMo به کار می‌رود)؛ Guardrails Hub `LlamaGuard7B` = اعتبارسنج اختیاری L0 (جایگزین NeMo نیست)؛ دروازهٔ داخلی |
| SOC | تله‌متری و تشخیص | `ELK`، `Grafana`، `SIEM` |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر OpenSSF MLSecOps (2025): اقدامات امنیتی مراحل چرخهٔ عمر
- NIST AI RMF: کارکرد Map / Measure در مراحل چرخهٔ عمر

**راهنمای پیاده‌سازی (این راهنما)**
- [نقاط کنترل چرخه عمر](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)
- [نگاشت OpenSSF در فصل ۱۱](11-governance-evidence.md#نگاشت-openssf-mlsecops-اوراق-سفید-۲۰۲۵)

## معماری لایه‌ای ابزارها

| لایه | نقش | حوزهٔ چرخهٔ عمر | نمونه ابزار |
| --- | --- | --- | --- |
| `L1 — Data and Experimentation` (داده و آزمایش) | ردیابی منشأ داده، نسخه‌گذاری و تکرارپذیری | ۲، ۵ | `MLflow`، `DVC`، `Great Expectations` |
| `L2 — Security Scanning and Testing` (اسکن و آزمون امنیتی) | `SAST/SCA`، اسکن آرتیفکت، IaC، آزمون خصمانه و LLM | ۳، ۷ | `Gitleaks`، `Trivy`، `Checkov`، `tfsec`، `SonarQube`، `lintML`، `ModelScan`، `ART`، `Garak`، `PyRIT`، `Promptfoo`، `Agentic Security`، `PurpleLlama`، `Mindgard`، `AI-exploits`، `AI-Infra-Guard` |
| `L3 — AI Supply Chain` (زنجیرهٔ تأمین هوش مصنوعی) | `SBOM/AI-BOM`، امضا و اصالت (`provenance`) | ۲، ۹ | `Syft`، `CycloneDX`، `Cosign`، `Sigstore`، `SLSA` |
| `L4 — Policy-as-Code` (سیاست به‌عنوان کد) | تصمیم انتشار و انطباق مجموعه داده | ۴، ۸ | `OPA`، `Conftest`، `Kyverno` |
| `L5 — Registry and Deployment` (رجیستری و استقرار) | ذخیره‌سازی مدل امضاشده، آرتیفکت‌های مدل OCI، اسرار و کلیدها | ۹، ۱۰ | `Model Registry`، بسته‌های مدل OCI (مانند آرتیفکت‌های Docker Model Runner)، `S3/Nexus`، `Vault/KMS` |
| `L6 — Runtime and Guardrails` (زمان اجرا و گاردریل‌ها) | فیلترینگ پرامپت، پالایش محتوا و دروازهٔ هوش مصنوعی | تولید (`Production`) | دروازهٔ داخلی؛ `NeMo Guardrails` (ریل‌ها)؛ Meta `Llama Guard` (مدل پالایش، معمولاً از طریق NeMo)؛ Hub `LlamaGuard7B` (L0 اختیاری — جایگزین NeMo نیست)؛ `Lakera Guard`؛ `Patronus` |
| `L7 — Observability and SOC` (مشاهده‌پذیری و SOC) | انحراف/رانش (`Drift`)، هشدار و SIEM | ۱۰ | `ELK`، `Grafana`، `Evidently`، `WhyLabs`، `HiddenLayer`، `Protect AI AIRS` |

### کنترل‌های تکمیلی زمان اجرا (L6):

| کنترل | هدف |
| --- | --- |
| پایش رفتار عامل (`Agent Behavior Monitoring`) | تشخیص تصمیم‌های خودکار غیرعادی |
| سیاست اجرای ابزار (`Tool Execution Policy`) | محدودکردن کنش‌های عامل |
| جداسازی زمان اجرا (`Runtime Isolation`) | جلوگیری از گسترش حمله میان سامانه‌ها |
| پایش منابع (`Resource Monitoring`) | تشخیص بارهای کاری غیرمجاز هوش مصنوعی |
| تحلیل نشست (`Session Analysis`) | تشخیص الگوهای حملهٔ چندمرحله‌ای |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر OpenSSF MLSecOps (2025): ابزارهای مشترک در همهٔ لایه‌ها (Sigstore، SLSA، Scorecard، GUAC)
- OWASP AI Exchange: [جدول تناوبی امنیت هوش مصنوعی](https://owaspai.org/go/periodictable/) — هم‌راستایی لایه‌های L1-L7

**راهنمای پیاده‌سازی (این راهنما)**
- [نگاشت اصلی](#نگاشت-اصلی)
- [پیوست: مرجع اطلاع‌رسان دستورات ابزارها](#پیوست-مرجع-اطلاعرسان-دستورات-ابزارها)

## پیوست: مرجع اطلاع‌رسان دستورات ابزارها

> **بخش اختیاری.** نگاشت‌ها و لایه‌های چرخهٔ عمر در بالا برای بازبینی معماری و حاکمیت کافی هستند. از این پیوست هنگام انتخاب ابزار و نوشتن دستورات جمع‌آوری شواهد استفاده کنید.

### اصل طراحی: کنترل‌ها باید از یک تصمیم مستند پشتیبانی کنند

```text
observe → parse result → decision (pass/fail/exception) → evidence → review

```

ابزاری که فقط گزارش می‌سازد اما کسی خروجی آن را بررسی نمی‌کند یا به تصمیم انتشار متصل نیست، یک ضدالگو (`Anti-pattern`، فصل ۹) به شمار می‌آید. در پایپ‌لاین‌های خودکار، ابزارها معمولاً `exit code != 0` یا `JSON` ساختاریافته برمی‌گردانند؛ در محیط‌های دستی یا سرویس‌های مدیریت‌شده نیز خروجی‌ها را یک تأییدکننده یا گردش‌کار GRC بازبینی می‌کند. الزام اصلی **تصمیم‌گیری مستند** است، نه یک نوع خاص از اتوماسیون.

### L2 — اسکن آرتیفکت مدل: ModelScan

هدف: شناسایی کد مخرب و عملیات ناامن در فایل‌های مدل (`pickle`، `H5`، `SavedModel`، `PyTorch`) پیش از `load`.

```bash
pip install modelscan
# Scan a model file or folder
modelscan -p ./models/model.pkl
# JSON output for Evidence Pack
modelscan -p ./models/ -r json -o modelscan-report.json

```

رفتار تصمیم‌گیری: `modelscan` کدهای خروجی زیر را برمی‌گرداند تا از تصمیم انتشار خودکار یا دستی پشتیبانی کند:

| کد خروجی | معنا | تصمیم پیشنهادی |
| --- | --- | --- |
| `0` | پاک، بدون آسیب‌پذیری | ادامه |
| `1` | اسکن موفق، **آسیب‌پذیری یافت شد** | رد یا ارجاع به سطح بالاتر (`escalate`) |
| `2` | خطای اسکن | بررسی و توقف |
| `3` | فایل پشتیبانی‌نشده | هشدار |
| `4` | خطای نحوهٔ استفاده | اصلاح دستور |

شواهد: فایل `modelscan-report.json`. این کنترل به نقطهٔ کنترل چرخهٔ عمر ۲ (`Load Artifacts`) نگاشت می‌شود.

برای بررسی ایستای هدر فایل‌ها بدون نیاز به وابستگی و بدون اجرای آرشیوها یا جریان‌های `pickle` نامطمئن، ابزار مرجع مخزن [`scripts/ai_security_scan.py`](../scripts/README.fa.md) (`python scripts/ai_security_scan.py --model ./models/ --json`) را ببینید.

### L2 — اسکن رازها: Gitleaks

هدف: کشف کلیدهای API، توکن‌ها و اعتبارنامه‌ها در کد، نوت‌بوک‌ها و تاریخچهٔ git.

```bash
# Scan repository and return non-zero if a secret is found
gitleaks detect --source . --report-format json --report-path gitleaks-report.json --exit-code 1

```

رفتار تصمیم‌گیری: با `--exit-code 1`، پیدا شدن هرگونه اسرار (`secret`) باید تصمیم انتشار را رد کند یا به سطح بالاتر ارجاع دهد. شواهد: `gitleaks-report.json`.

### L2 — اسکن وابستگی و کانتینر: Trivy

هدف: `SCA` برای وابستگی‌ها، اسکن ایمیج کانتینر و شناسایی پیکربندی نادرست IaC.

```bash
# Scan project dependencies
trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL --exit-code 1 .
# Scan inference service image
trivy image --severity CRITICAL --exit-code 1 myorg/llm-serving:1.4.0

```

رفتار تصمیم‌گیری: ترکیب `--exit-code 1` با `--severity CRITICAL` یافته‌هایی را جدا می‌کند که باید انتشار را مسدود یا ارجاع دهند. شواهد: خروجی با `--format json`.

### L2 — اسکن نوت‌بوک: NB Defense و lintML

هدف: نوت‌بوک‌ها و کدهای ML اغلب حاوی اسرار (`secrets`)، خروجی‌های حساس و الگوهای ناامن هستند.

```bash
# NB Defense for notebook scanning
pip install nbdefense && nbdefense scan ./notebooks/
# lintML: security linter for ML code (from Nvidia); requires Docker for underlying scanners
pipx run lintml ./src/

```

رفتار تصمیم‌گیری: یافتن هر نوع اسرار یا الگوی پرخطر باید انتشار را مسدود یا ارجاع دهد. این کنترل به نقطهٔ کنترل چرخهٔ عمر ۳ نگاشت می‌شود.

### L2 — آزمون خصمانه مدل کلاسیک: ART

هدف: اندازه‌گیری مقاومت مدل‌های `Tabular/Vision/Speech` در برابر ورودی دست‌کاری‌شده و محاسبهٔ `ASR`.

```python
from art.estimators.classification import SklearnClassifier
# Use vision/tabular-appropriate attacks only (PGD/FGSM are typical for image models;
# for tabular/text models, select attack classes supported by ART for your modality)
from art.attacks.evasion import FastGradientMethod, ProjectedGradientDescent

classifier = SklearnClassifier(model=model)
attack = ProjectedGradientDescent(estimator=classifier, eps=0.1)
x_adv = attack.generate(x=x_test)
asr = compute_attack_success_rate(model, x_test, x_adv, y_test)
assert asr <= BASELINE_ASR + 0.02, "ASR exceeded threat model threshold"

```

رفتار تصمیم‌گیری: `ASR` را با خط مبنا (`baseline`) مقایسه کنید؛ عبور از آستانهٔ مدل تهدید باید انتشار را مسدود یا ارجاع دهد. شواهد: گزارش `ASR @ epsilon` و هش (Hash/Digest) مجموعه آزمون.

### روش‌شناسی تیم قرمز هوش مصنوعی مولد (هشت فاز)

پیش از انتخاب ابزار، اعتبارسنجی در **CP 7** را به‌شکل یک چرخهٔ مشخص تیم قرمز ساختاردهی کنید (نام فازها را متناسب با برنامهٔ خود تنظیم نمایید):

1. **Plan (برنامه‌ریزی)** — تعیین محدوده، قواعد اجرا و آستانه‌های پذیرش  
2. **Recon (شناسایی)** — فهرست‌برداری مدل/API/RAG/عامل و مرزهای اعتماد  
3. **Map attack surface (نگاشت سطح حمله)** — پرامپت‌ها، ابزارها، MCP، حافظه، بازیابی و کانال‌های چندوجهی  
4. **Exploit (بهره‌برداری)** — تزریق پرامپت، جیلبریک (`jailbreak`)، سوءاستفاده از ابزار، مسموم‌سازی و وارونه‌سازی مدل  
5. **Persist (ماندگاری)** — بررسی ماندگاری حمله در حافظه، RAG یا شاخص (`index`)  
6. **Impact (اثر)** — ارزیابی پیامد بر محرمانگی، یکپارچگی، ایمنی و زیان ناشی از کلاهبرداری  
7. **Report (گزارش)** — ثبت در بخش امنیت بسته شواهد (`Evidence Pack`) همراه با هش‌ها (`Hash/Digest`)  
8. **Remediate (رفع و اصلاح)** — اصلاح آسیب‌پذیری، آزمون مجدد و به‌روزرسانی گیت‌ها  

هر فاز را دست‌کم به یک ابزار L2 در زیر متصل کنید (Garak، Promptfoo، PyRIT، ART، PrivacyRaven یا مجموعه‌های آزمون سازمانی). فیلد `redTeamPhasesCompleted` را در بسته شواهد ماشینی ثبت نمایید. نمونه‌های سیاست به‌عنوان کد برای انتشار/پذیرش: [`policies/`](../policies/fa/README.md).

### L2 — اجراکننده‌های محلی سازگار با OpenAI برای CP 7

هدف: اجرای همان مجموعه‌های امنیتی LLM روی یک نشانی پایهٔ **محلی** سازگار با OpenAI تا پرامپت‌ها و داده‌های آزمون در جریان توسعه و CI از APIهای عمومی خارج نشوند. **Docker Model Runner (DMR)** یکی از این اجراکننده‌هاست: مدل‌های بسته‌بندی‌شده به‌عنوان **آرتیفکت‌های OCI** را سرویس‌دهی می‌کند و با Compose / Testcontainers هماهنگ می‌شود. ابزارهای هم‌رده مانند Ollama نقش مشابهی خارج از مدل بسته‌بندی Docker دارند.

| رویه | الزام |
|---|---|
| هدف (`Target`) | Garak، Promptfoo یا ابزارهای آزمون سازمانی را به نشانی پایهٔ محلی متصل کنید (مسیر پیش‌فرض میزبان DMR در صورت فعال‌بودن TCP معمولاً `http://localhost:12434/engines/v1` است) |
| هویت مدل تحت آزمون | **هش (Hash/Digest) مانیفست OCI** (و نام/نسخهٔ موتور) را ثبت کنید، نه فقط یک برچسب (`tag`) |
| شبکه | فرض کنید API اجراکننده **بدون احراز هویت** است؛ پورت TCP میزبان را روی شبکه‌های اشتراکی باز نکنید و اجراکننده‌های CI را ایزوله نگه دارید |
| محدودهٔ کاربرد | اجراکننده‌های محلی مخصوص **CP 7 و حلقه‌های توسعه‌دهنده** هستند. سرویس‌دهی تولید همچنان در [فصل ۱۶](16-kubernetes-deployment-reference.md) / [E.1.3](17-appendix-e-implementation-reference.md#e13-llm-خودمیزبان-vllmkserve-روی-kubernetes) است. کارت معماری: [E.1.7](17-appendix-e-implementation-reference.md#e17-استنتاج-محلی-توسعهدهنده-docker-model-runner). نکات زنجیرهٔ تأمین: [آرتیفکت‌های OCI در فصل ۵](05-model-artifact-supply-chain.md#مدلها-به-عنوان-آرتیفکتهای-oci-لایه-توزیع). |

رفتار تصمیم‌گیری: قبولی (`Pass`) در مجموعه آزمون محلی، جایگزین شواهد دروازهٔ تولید، سیاست پذیرش (`admission`) یا API مدیریت‌شده نمی‌شود و آن‌ها را حذف نمی‌کند. شواهد: گزارش مجموعه آزمون + `model_oci_digest` + نسخهٔ اجراکننده/موتور.

### L2 — آزمون امنیتی LLM: Garak

هدف: اسکن آسیب‌پذیری‌های `LLM` با افزونه‌های کاوشگر (`probe`) قابل پیکربندی (تزریق پرامپت، جیلبریک، کدگذاری، نشت و سمّیت). تعداد کاوشگرها بر اساس نسخه و پیکربندی تغییر می‌کند — برای فهرست به‌روز به [مستندات Garak](https://github.com/NVIDIA/garak) مراجعه کنید.

```bash
python -m pip install -U garak
# Run OWASP LLM01-related probes on a model
python -m garak --target_type openai --target_name gpt-4o \
  --probes promptinject,dan,encoding,leakreplay \
  --report_prefix garak-ci
# Filter probes by OWASP tag
python -m garak --target_type huggingface --target_name my-model --probe_tags owasp:llm01

```

رفتار تصمیم‌گیری: `garak` گزارشی در قالب `JSONL` با نرخ موفقیت هر کاوشگر تولید می‌کند؛ بازبین‌ها یا اتوماسیون باید نرخ دور زدن (`bypass rate`) را با آستانهٔ مدل تهدید بسنجند و در صورت عبور از آستانه، انتشار را مسدود یا ارجاع دهند. شواهد: `garak-ci.report.jsonl`.

### L2 — تیم قرمز و ارزیابی LLM/RAG/Agent: Promptfoo

هدف: تیم قرمز خودکار با پشتیبانی از چارچوب‌های قابل افزودن (مانند `owasp:llm` و مجموعه‌های سفارشی). سیاست‌های سازمانی را به آزمون‌ها نگاشت کنید؛ پوشش **EU AI Act** به مجموعه دادهٔ آزمون (`test corpus`) خودتان وابسته است — بدون بررسی مستندات افزونهٔ Promptfoo برای نسخهٔ مورد استفاده، فرض نکنید بستهٔ انطباق حقوقی آماده وجود دارد.

نمونه `promptfooconfig.yaml`:

```yaml
targets:
  - id: https
    label: prod-assistant
    config:
      url: https://api.staging.example/llm   # use staging endpoint; authenticate via CI secret
      method: POST
      headers: { 'Content-Type': 'application/json' }
      body: { prompt: '{{prompt}}' }
redteam:
  frameworks:
    - owasp:llm
    - mitre:atlas
  plugins:
    - owasp:llm
    - pii
    - rag-poisoning
  strategies:
    - prompt-injection
    - jailbreak

```

```bash
# Run red team in CI with context logging
npx promptfoo@latest redteam run -c promptfooconfig.yaml -o results.json \
  --tag git.sha="$CI_COMMIT_SHA"

```

رفتار تصمیم‌گیری: خروجی `results.json` با آستانهٔ پذیرش (مثلاً صفر مورد دور زدن بحرانی) مقایسه می‌شود. شواهد: `results.json` + برچسب کامیت.

### L2 — تیم قرمز چندمرحله‌ای: Microsoft PyRIT

هدف: خودکارسازی حملات چندنوبتی (`multi-turn`) و جیلبریک پیشرفته برای LLM و عامل.

```bash
pip install pyrit
# PyRIT is typically run as an orchestrator script (multi-turn attack)
python redteam/pyrit_orchestrator.py --target prod-assistant --strategy crescendo

```

رفتار تصمیم‌گیری: مناسب برای آزمون عمیق فصلی یا پیش از انتشارهای بزرگ است، نه هر بیلد. شواهد: گزارش مکالمه و نتیجه.

### L2 — اسکن ایستای سرور MCP: mcps-audit *(نوظهور)*

هدف: اسکن کد منبع سرور MCP (`.js`، `.ts`، `.py`، `.json`) برای یافتن ضدالگوهای OWASP MCP Top 10 و Agentic AI Top 10 پیش از استقرار. **بلوغ: `Emerging / نوظهور`** — اسکنری متن‌باز و جامعه‌محور است؛ نویسندهٔ آن پیش‌نویس‌های فردی IETF مرتبط با امنیت رمزنگاری MCP را هم نگهداری می‌کند ([draft-sharif-mcps-secure-mcp](https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/)). پیش از استفاده به‌عنوان تنها مبنای تولید، حتماً اعتبارسنجی‌اش کنید و شواهد مبتنی بر قابلیت («گزارش اسکن ایستای سرور MCP») را بر اجبار به یک باینری خاص ترجیح دهید.

```bash
npm install -g mcps-audit
mcps-audit ./services/my-mcp-server
mcps-audit ./services/my-mcp-server --json > mcp-audit.json
```

رفتار تصمیم‌گیری: وضعیت خروج CLI و خروجی `--json` را تجزیه کنید؛ یافته‌های بحرانی از کلاس‌های MCP01/MCP03/MCP04/MCP05/MCP07 باید انتشار را مسدود یا ارجاع دهند. شواهد: JSON گزارش اسکن ایستا در بسته شواهد (`Evidence Pack`). این ابزار را به‌عنوان بخشی از نقطهٔ کنترل چرخهٔ عمر ۳ در مخازن سرورهای MCP اجرا کنید و در زمان اجرا با دروازهٔ MCP ترکیب نمایید (فصل ۷).

مرجع: [razashariff/mcps-audit](https://github.com/razashariff/mcps-audit)

### L2 — اسکن پیکربندی MCP نصب‌شده: Snyk Agent Scan (mcp-scan) *(بالغ)*

هدف: کشف و اسکن پیکربندی‌های **نصب‌شدهٔ** MCP (در Cursor، Claude Desktop، VS Code، Windsurf و غیره) برای یافتن مسموم‌سازی ابزار، هم‌پوشانی/سایه‌اندازی ابزار (`tool shadowing`) و تزریق پرامپت در خروجی زندهٔ `tools/list`.

```bash
export SNYK_TOKEN=your-token
uvx snyk-agent-scan@latest --json > agent-scan.json
uvx snyk-agent-scan@latest ~/.cursor/mcp.json
```

رفتار تصمیم‌گیری: **این ابزار کنترل انتشار مدل نیست** — آن را برای ممیزی ایستگاه کاری توسعه‌دهندگان، کشف MCP09 و بهداشت SOC به کار ببرید. تجزیهٔ خروجی `--json` هنوز آزمایشی است؛ بدون قفل‌کردن/پین‌کردن (`Pin`) نسخه، منطق برنامه را به‌صورت ثابت (`hard-code`) به کدهای خطا وابسته نکنید. اگر به پیکربندی‌ها اعتماد ندارید، ابزار را درون یک **محیط ایزوله (`sandbox`)** اجرا کنید.

مرجع: [invariantlabs-ai/mcp-scan](https://github.com/invariantlabs-ai/mcp-scan) (Snyk Agent Scan)

### L2 — اسکن MCP نصب‌شده (جایگزین): MCP-Shield *(نوظهور)*

هدف: اسکن سرورهای MCP نصب‌شده برای کشف مسموم‌سازی ابزار، کانال‌های نشت/خروج غیرمجاز داده (`exfiltration`) و ارتقای غیرمجاز سطح دسترسی میان مبدأهای مختلف — مکمل Agent Scan. **بلوغ: `Emerging / نوظهور`** — پیش از استفاده به‌عنوان مبنای تولید اعتبارسنجی شود.

مرجع: [riseandignite/mcp-shield](https://github.com/riseandignite/mcp-shield)

### L3 — تولید SBOM: Syft

هدف: فهرست‌برداری از وابستگی‌های نرم‌افزاری برای شفافیت زنجیرهٔ تأمین.

```bash
# Install
curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh -s -- -b /usr/local/bin
# SBOM from project environment and image
syft dir:. -o cyclonedx-json=sbom.cdx.json
syft myorg/llm-serving:1.4.0 -o spdx-json=image-sbom.spdx.json

```

شواهد: `sbom.cdx.json`. این آرتیفکت در نقاط کنترل ۲ و ۹ تولید می‌شود.

### L3 — تولید AI-BOM (ML-BOM): CycloneDX / cdxgen

هدف: فراتر رفتن از SBOM ساده و ثبت مدل، مجموعه داده، پرامپت و سرویس‌های هوش مصنوعی. استاندارد `CycloneDX 1.7` (تصویب‌شده در ۲۰۲۵، ECMA-424) از `ML-BOM` پشتیبانی می‌کند.

```bash
# With cdxgen (OWASP CycloneDX project)
# Generate dedicated AI-BOM including model, prompt, and MCP
npx @cyclonedx/cdxgen@latest aibom .
# Or full mode with governance audit
npx @cyclonedx/cdxgen@latest -r --include-formulation -o aibom.json --bom-audit --bom-audit-categories ai-bom

```

برای مدل‌های HuggingFace، ابزار `OWASP AIBOM Generator` فراداده‌های کارت مدل (`model card`) را استخراج می‌کند. شواهد: `aibom.json` (شامل هش (Hash/Digest) هر فایل وزن، نسخهٔ مجموعه داده و اصالت). برای انطباق، می‌توان AI-BOM را با الزامات `EU AI Act Annex IV` مقایسه کرد (فصل ۱۱).

### L3 — امضای مدل: Sigstore model-signing

هدف: امضای رمزنگاری مدل برای اثبات اصالت و جلوگیری از دست‌کاری. پروژهٔ `sigstore/model-transparency` (نسخهٔ ۱.۰ در ۲۰۲۵، با همکاری OpenSSF/NVIDIA/HiddenLayer) اختصاصاً برای مدل‌های ML طراحی شده و امضاها را در لاگ شفافیت `Rekor` ثبت می‌کند.

```bash
pip install model-signing
# Keyless signing with Sigstore (default)
model_signing sign ./models/model.safetensors --signature model.sig
# Verify before deployment
model_signing verify ./models/model.safetensors \
  --signature model.sig \
  --identity "ci@myorg.com" \
  --identity_provider "https://token.actions.githubusercontent.com"

```

رفتار تصمیم‌گیری: اگر `verify` شکست بخورد، استقرار باید متوقف شود یا به‌صورت رسمی ارجاع داده شود. شواهد: `model.sig` + رکورد Rekor (در صورت استفاده). **محرمانگی:** لاگ‌های شفافیت عمومی ممکن است برای مدل‌های اختصاصی مناسب نباشند — در صورت نیاز از گواهی خصوصی یا لاگ‌های تحت کنترل سازمان استفاده کنید؛ فصل ۵ را ببینید. `Cosign` نیز برای امضای کانتینر و آرتیفکت‌های عمومی کاربرد دارد.

### L4 — سیاست به‌عنوان کد: OPA / Conftest

هدف: تبدیل سیاست‌های امنیتی به کد قابل اجرا برای نقاط تصمیم‌گیری چرخهٔ عمر، مانند نقاط کنترل ۴ و ۸.

نمونه سیاست (**OPA Rego v1**، هم‌راستا با [`schemas/evidence-pack.schema.json`](../schemas/fa/evidence-pack.schema.md)؛ نمونهٔ کامل پذیرش در [`policies/cp8_cp9_admission.rego`](../policies/fa/cp8_cp9_admission.md)):

```rego
# Conftest defaults to `package main`; use `--namespace` / `--all-namespaces` if you rename it
package main

import rego.v1

deny contains msg if {
  input.lifecycleControlGates.cp4_dataAndRagAclGate.status != "PASS"
  msg := "CP4 data/RAG ACL gate failed"
}

deny contains msg if {
  not input.cryptographicProvenance.cp9_checkpointVerified == true
  msg := "CP9 model integrity/provenance checkpoint not verified"
}

deny contains msg if {
  input.lifecycleControlGates.cp7_adversarialAndRedTeamGate.unreadableArtifactsDetected == true
  msg := "Unreadable or obfuscated model artifact detected"
}
```

```bash
# Run Rego unit tests and evaluate an Evidence Pack JSON or K8s inference YAML
conftest verify --policy ./policies
conftest test --policy ./policies schemas/examples/evidence-pack.example.json
conftest test --policy ./policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
```

رفتار تصمیم‌گیری: هر `deny` باید تصمیم انتشار را مسدود یا ارجاع دهد. شواهد: لاگ تصمیم `OPA/Conftest`.

### L6 — گاردریل زمان اجرا: NeMo Guardrails

هدف: کنترل قابل برنامه‌ریزی **زمان اجرا** برای برنامه‌های LLM (ریل‌های ورودی، بازیابی، گفتگو، اجرا و خروجی) — نه یک اسکنر CI. مخزن اصلی: [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)؛ مستندات: [راهنمای توسعه‌دهنده NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/overview).

**این سه نام را با هم اشتباه نگیرید:**

| نام | چیست | نقش در این راهنما |
| --- | --- | --- |
| `NeMo Guardrails` | **موتور اعمال ریل‌های** متن‌باز (Colang + `config.yml`، Python SDK / سرور FastAPI) | الگوی اصلی L6 برای ریل‌های قابل برنامه‌ریزی مبتنی بر دروازه (`gateway-style`) |
| Meta `Llama Guard` | **مدل پالایش محتوا** (مانند LlamaGuard-7B و نسخه‌های بعدی Llama Guard) | طبقه‌بند سیاست محتوا؛ معمولاً به‌عنوان ریل ورودی/خروجی در NeMo متصل می‌شود |
| Guardrails Hub `LlamaGuard7B` | لایهٔ پوششی **اعتبارسنج** هاب ([guardrails-ai/llamaguard-7b](https://github.com/guardrails-ai/llamaguard-7b)؛ مخزن آرشیو شده — از مونو-ریپوی Hub / `guardrails-ai-llamaguard-7b` استفاده کنید) | اعتبارسنجی اختیاری رشته‌ای L0 در کد برنامه؛ وابسته به استنتاج از راه دور Hub — جایگزین ریل‌های NeMo یا Intent Gate نیست |

NeMo به‌صورت توکار جریان **`llama guard check input` / `llama guard check output`** را ارائه می‌دهد که مدلی با `type: llama_guard` را صدا می‌زند ([یکپارچه‌سازی Llama-Guard](https://docs.nvidia.com/nemo/guardrails/configure-guardrails/guardrail-catalog/third-party/llama-guard)). اگر هم‌اکنون NeMo را اجرا می‌کنید، این مسیر را بر نصب جداگانهٔ فقط-Hub ترجیح دهید.

```bash
pip install nemoguardrails

```

```yaml
# config.yml (illustrative — pin models/endpoints in your environment)
models:
  - type: main
    engine: openai
    model: gpt-4o-mini
  - type: llama_guard
    engine: openai
    model: meta-llama/LlamaGuard-7b
    parameters:
      base_url: "http://llamaguard:8000/v1"
      api_key: EMPTY

rails:
  input:
    flows:
      - llama guard check input
      - jailbreak detection heuristics
  output:
    flows:
      - llama guard check output
      - self check output

```

رفتار زمان اجرا: ریل‌ها در **تولید و پیش‌تولید (`staging`)** اجرا می‌شوند، نه به‌جای آزمون‌های زمان بیلد در CP7. تله‌متری مسدودسازی/اجازه و نقض سیاست باید به `SIEM` ارسال شود (فصل ۱۰). ابزارهای تیم قرمز CP7 (`Garak`، `Promptfoo`، `DeepTeam`) باید نقطهٔ پایانی پیش‌تولید **مجهز به گاردریل** را هدف بگیرند، نه مدل خام پشت ریل‌ها را. جایگزین‌ها و مکمل‌ها: دروازهٔ داخلی، `Lakera Guard` و Patronus؛ اعتبارسنج‌های Hub فقط به‌عنوان بررسی پشتیبان L0 به کار می‌روند ([محدودیت‌های گاردریل](07-llm-rag-security.md#محدودیتهای-نگهبانها)).

### L2 — آزمون زیرساخت MLOps و عامل

هدف: علاوه بر مدل و LLM، خود زیرساخت `MLOps` و منطق عامل نیز باید تست و ارزیابی شوند (فصل ۵).

```bash
# AI-exploits (Protect AI): known exploits against MLOps systems such as MLflow/Ray
git clone https://github.com/protectai/ai-exploits && cd ai-exploits
# AI-Infra-Guard (Tencent): discover security risks in AI infrastructure
# Agentic Security: red team for agents and tool misuse
pip install agentic_security

```

رفتار: این آزمون‌ها معمولاً در محیط پیش‌تولید (`staging`) و به‌صورت فصلی یا پیش از انتشارهای مهم اجرا می‌شوند، نه در هر بیلد. یافته‌های بحرانی باید انتشار را متوقف کنند.

### L2 — ممیزی حریم خصوصی مدل

هدف: اندازه‌گیری ریسک `Membership Inference` و `Model Inversion` پیش از انتشار مدلی که روی داده‌های حساس آموزش دیده است (فصل ۴).

```bash
# PrivacyRaven (Trail of Bits): black-box privacy leakage test
pip install privacyraven
# ML Privacy Meter: quantitative leakage risk assessment
pip install ml-privacy-meter

```

رفتار تصمیم‌گیری: اگر نرخ موفقیت `membership inference` از آستانهٔ مدل تهدید فراتر رفت، مدل باید با `DP-SGD` بازآموزی شود، سخت‌سازی (`hardened`) گردد یا برای پذیرش ریسک ارجاع داده شود. شواهد: گزارش ریسک حریم خصوصی.

### جدول خلاصه: ابزار، دستور و رفتار تصمیم‌گیری

| ابزار | نقطه کنترل / حوزه | دستور نمونه | معیار تصمیم‌گیری |
| --- | --- | --- | --- |
| `ModelScan` (+ نمونه [`ai_security_scan.py`](../scripts/README.fa.md)) | ۲ بارگذاری (`Load`) | `modelscan -p model.pkl -r json` / `ai_security_scan.py --model ./models/` | سریال‌سازی ناامن یا یافتهٔ هدر باینری |
| `Gitleaks` | ۳ اسکن (`Scan`) | `gitleaks detect --exit-code 1` | یافتن هرگونه اسرار (`secret`) |
| `Trivy` | ۳ اسکن (`Scan`) | `trivy fs --exit-code 1 --severity CRITICAL` | CVE بحرانی |
| `lintML` / `NB Defense` | ۳ اسکن (`Scan`) | `lintml ./src` / `nbdefense scan` | الگوی ناامن یا اسرار (`secret`) |
| `ART` | ۷ آزمون (`Test`) | اسکریپت پایتون + assert ASR | `ASR > baseline+δ` |
| `Garak` | ۷ آزمون (`Test`) | `garak --probes promptinject ...` | نرخ دور زدن بالا |
| `Promptfoo` | ۷ آزمون (`Test`) | `promptfoo redteam run` | critical bypass > 0 |
| `Syft` | ۲، ۹ | `syft dir:. -o cyclonedx-json` | — (تولید شواهد) |
| `cdxgen aibom` | ۲، ۹ | `aibom .` | — (تولید شواهد؛ اعمال کامل‌بودن از طریق `Conftest/OPA`) |
| `model-signing` | ۹ امضا (`Sign`) | `model_signing sign/verify` | شکست در راستی‌آزمایی (`Verify failure`) |
| `Conftest/OPA` | ۴، ۸ تصمیم (`Decision`) | `conftest test evidence.json` | هر `deny` |
| `mcps-audit` *(Emerging / نوظهور)* | ۳ اسکن (مخازن MCP) | `mcps-audit ./mcp-server --json` | یافته‌های بحرانی MCP (قابلیت: گزارش اسکن ایستا) |
| `mcp-scan` (Snyk Agent Scan) *(Mature / بالغ)* | بهداشت ایستگاه کاری / SOC | `uvx snyk-agent-scan@latest --json` | MCP سایه / مسموم‌سازی ابزار (گیت مسدودکنندهٔ CI نیست) |
| `MCP-Shield` *(Emerging / نوظهور)* | بهداشت ایستگاه کاری / SOC | مطابق مستندات ابزار | مسموم‌سازی ابزار / کانال نشت/خروج غیرمجاز داده |
| `NeMo Guardrails` (+ ریل `Llama Guard`) | زمان اجرا (`CP10`) | ریل‌های `config.yml` / سرور `nemoguardrails` | به‌عنوان گیت CI موضوعیت ندارد؛ مسدودسازی/اجازه + سنجه‌های سیاست → SIEM |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- OpenSSF: `Sigstore model-signing`؛ محورهای اصالت SLSA
- OWASP LLM Top 10 (2025): `LLM01`، `LLM03`
- OWASP MCP Top 10: محورهای اسکن سرور MCP
- EU AI Act: مادهٔ ۱۱ مستندات فنی (مرتبط با AI-BOM)

**راهنمای پیاده‌سازی (این راهنما)**
- [بسته شواهد (Evidence Pack)](11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) (فصل ۱۱)
- [مدل تصمیم انتشار](06-pipeline.md#مدل-تصمیمگیری-انتشار) (فصل ۶)

**نکات عملیاتی و محدوده**
- *نمونه‌های CLI و جداول کد خروجی الگوهای پیاده‌سازی هستند؛ نسخه‌ها و خروجی ابزارها را در محیط خودتان اعتبارسنجی کنید.*

## نگاشت OWASP ML Top 10 به مراحل MLOps

این جدول برای مدل‌های کلاسیک و چرخهٔ عمر `MLOps` کاربرد دارد. توجه داشته باشید `OWASP ML Top 10` همچنان در وضعیت پیش‌نویس است و شناسه‌ها ممکن است تغییر کنند:

| مرحلهٔ `MLOps` | تهدیدهای مرتبط |
| --- | --- |
| `Planning and Design` (برنامه‌ریزی و طراحی) | همهٔ تهدیدها، چون طراحی ضعیف ریسک را در سراسر چرخهٔ عمر پخش می‌کند |
| `Data Engineering` (مهندسی داده) | `ML02 Poisoning`، `ML06 Supply Chain`، `ML08 Skewing` |
| `Experimentation` (آزمایش) | `ML06`، `ML07 Transfer Learning`، `ML10 Model Poisoning` |
| `Pipeline Dev & Test` (توسعه و آزمون پایپ‌لاین) | `ML02`، `ML06`، `ML10` |
| `CI / CD` | `ML06 Supply Chain` |
| `Continuous Training` (آموزش پیوسته) | `ML02`، `ML06`، `ML08`، `ML10` |
| `Model Serving` (سرویس‌دهی مدل) | `ML01 Input Manipulation`، `ML03 Inversion`، `ML04 Membership`، `ML05 Theft`، `ML09 Output Integrity` |
| `Continuous Monitoring` (پایش پیوسته) | `ML01`، `ML02`، `ML08 Skewing`، `ML09` |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- OWASP ML Top 10 (پیش‌نویس): شناسه‌های تهدید در جدول بالا — شناسه‌ها ممکن است تغییر کنند
- وایت‌پیپر OpenSSF MLSecOps (2025): هم‌راستایی مراحل چرخهٔ عمر MLOps

**راهنمای پیاده‌سازی (این راهنما)**
- [نگاشت OpenSSF MLSecOps](11-governance-evidence.md#نگاشت-openssf-mlsecops-اوراق-سفید-۲۰۲۵) (فصل ۱۱)
- [نقاط کنترل چرخه عمر](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)

## کارت مرجع تهدید، کنترل و ابزار

نسخهٔ یکپارچه و کامل این کارت (همراه با ستون `Phase` و جزئیات بیشتر) در **پیوست A فصل ۱۵** آمده است. برای جلوگیری از تکرار، جدول کامل نگاشت تهدیدها به ابزارها و مراحل چرخهٔ عمر را در آن پیوست ببینید.

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- OWASP AI Exchange: [ماتریس امنیت هوش مصنوعی](https://owaspai.org/go/aisecuritymatrix/)
- MITRE ATLAS: نگاشت کامل تکنیک‌ها در [پیوست B](15-conclusion-appendix.md#پیوست-b-نگاشت-mitre-atlas) (فصل ۱۵)

**راهنمای پیاده‌سازی (این راهنما)**
- [پیوست A - کارت مرجع تهدید، کنترل و ابزار](15-conclusion-appendix.md#پیوست-a-کارت-مرجع-تهدید-کنترل-و-ابزار) (فصل ۱۵)

## نگاشت MITRE ATLAS

> این جدول نگاشت مرجع (اصلی) ATLAS در کل راهنما است؛ زیرمجموعهٔ SOC در فصل ۱۰ و پیوست B در فصل ۱۵ از همین جدول گرفته شده‌اند.

| تهدید | تکنیک | شناسه |
| --- | --- | --- |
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
| گسترش و انتشار کرم هوش مصنوعی *(Emerging / نوظهور)* | نزدیک‌ترین تکنیک ATLAS: `AML.T0061` (خودتکثیری پرامپت LLM)؛ مرتبط: `AML.T0070` (مسموم‌سازی RAG)، `AML.T0080` (مسموم‌سازی زمینه)؛ اولویت با مرزهای دریافت داده و عامل | - |
| سوءاستفاده از منابع مدل | `Cost Harvesting` | `AML.T0034` |

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- MITRE ATLAS: تکنیک‌های جدول بالا - https://atlas.mitre.org/ (داده‌های ماشین‌خوان: https://github.com/mitre-atlas/atlas-data)
- OWASP LLM Top 10 (2025): نگاشت متقابل در [پیوست B](15-conclusion-appendix.md#پیوست-b-نگاشت-mitre-atlas) (فصل ۱۵)

## نقشه بازار ابزارهای تجاری

در کنار ابزارهای متن‌باز، اکوسیستم تجاری `MLSecOps` هم به‌سرعت در حال رشد است. این جدول برای معرفی **دسته‌بندی‌ها** در تصمیم‌های ساخت در برابر خرید (`build-vs-buy`) تهیه شده، نه تأییدیه یا تبلیغ محصول خاص. انتخاب نهایی باید بر اساس «معیارهای انتخاب ابزار» در بخش بعد انجام شود:

| دسته‌بندی | نمونه بازیگران بازار | کاربرد |
| --- | --- | --- |
| پلتفرم جامع امنیت هوش مصنوعی | `HiddenLayer`؛ `Protect AI` (Palo Alto Networks / Prisma AIRS، 2025)؛ `Robust Intelligence` (Cisco، 2024) | اسکن مدل، تشخیص تهدید، ممیزی |
| گاردریل / LLM زمان اجرا | `Lakera`، `Prompt Security`، `CalypsoAI`، `Lasso Security` | فیلترینگ پرامپت و خروجی در محیط تولید |
| حاکمیت و انطباق هوش مصنوعی | `Credo AI`، `Cranium` | حاکمیت، سیاست‌گذاری و مستندسازی انطباق |
| تیم قرمز تخصصی | `Adversa`، `Mindgard` | آزمون خصمانهٔ مدل‌ها و عامل‌ها |
| حریم خصوصی و دادهٔ مصنوعی | `Private AI`، `Nightfall`، `Gretel`، `Tonic`، `Skyflow` | ماسک‌کردن PII، DLP و دادهٔ مصنوعی |
| یادگیری فدرال امن | `Mithril Security`، `DynamoFL`، `Devron` | آموزش توزیع‌شده با حفظ حریم خصوصی |

توجه: ذکر نام محصولات صرفاً جهت آشنایی و نمونه است (نه تأییدیهٔ رسمی). مالکیت فروشندگان و یکپارچه‌سازی محصولات ممکن است پس از انتشار تغییر کرده باشد؛ پیش از خرید، وضعیت فعلی آن‌ها را بررسی کنید. ابتدا تهدید و کنترل مورد نیاز را مشخص نمایید، سپس گزینه‌های متن‌باز و تجاری را با معیارهای زیر بسنجید.

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- NIST AI RMF: کارکرد Govern (تصمیم ساخت در برابر خرید و ارزیابی تأمین‌کننده)
- ISO/IEC 42001: محورهای تأمین‌کننده و سرویس‌های هوش مصنوعی شخص ثالث

**راهنمای پیاده‌سازی (این راهنما)**
- [معیارهای انتخاب ابزار](#معیارهای-انتخاب-ابزار)
- [نگاشت اصلی](#نگاشت-اصلی)

**نکات عملیاتی و محدوده**
- *نام فروشندگان تجاری صرفاً جهت آشنایی و نمونهٔ هر دسته‌بندی است (نه تأییدیهٔ رسمی).*

## معیارهای انتخاب ابزار

یک ابزار مناسب باید ویژگی‌های زیر را داشته باشد:

* با `CI/CD` موجود یکپارچه شود.
* خروجی ساختاریافته برای `Evidence Pack` تولید کند.
* سیگنال روشن `pass/fail/exception` برای تصمیم‌های انتشار بدهد.
* قابل نسخه‌گذاری و ممیزی باشد.
* با سیاست‌های سازمانی هم‌راستا باشد.
* به استثناهای دستی دائمی وابسته نباشد.

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر OpenSSF MLSecOps (2025): محورهای یکپارچه‌سازی ابزار و امنیت زنجیرهٔ تأمین
- ISO/IEC 42001: برنامه‌ریزی و کنترل عملیاتی (ابزارها به‌عنوان پیاده‌سازی کنترل)
- NIST AI RMF: کارکرد Measure (کنترل‌های تولیدکنندهٔ شواهد)

**راهنمای پیاده‌سازی (این راهنما)**
- [بسته شواهد (Evidence Pack)](11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) (فصل ۱۱)
- [ضدالگوها - جایگزین‌کردن کنترل‌ها با ابزارها](09-anti-patterns.md#ضدالگوهای-رایج) (فصل ۹)

## تهدیدهای نوظهور بومی هوش مصنوعی (AI-native)

MLSecOps مدرن باید تهدیدهایی فراتر از حملات سنتی ML را پوشش دهد. تهدیدهای بومی هوش مصنوعی (`AI-native`) رفتار خودکار را وارد میدان می‌کنند؛ جایی که مهاجمان از خود سامانه‌های هوش مصنوعی برای کشف هدف، طراحی راهبرد حمله، حرکت در محیط‌های متصل و سوءاستفاده از زیرساخت هوش مصنوعی بهره می‌گیرند.

بنابراین برنامه‌های آیندهٔ MLSecOps باید موارد زیر را در بر بگیرند:

* امنیت رفتار عامل (`Agent behavior security`)
* کنترل خودمختاری در زمان اجرا (`Runtime autonomy control`)
* پایش بار کاری هوش مصنوعی (`AI workload monitoring`)
* تشخیص گسترش و انتشار (`Propagation detection`)
* تیم قرمز تطبیقی (`Adaptive red teaming`)

اعتبارسنجی امنیتی نباید فقط دقت یا ایمنی یک مدل را به‌تنهایی بسنجد؛ بلکه باید بررسی کند آیا کل سامانهٔ هوش مصنوعی در برابر رفتار حملهٔ خودکار تاب می‌آورد یا خیر.

### مراجع / نگاشت منبع

**چارچوب‌ها و استانداردها**
- محورهای کرم هوش مصنوعی و انتشار خودکار — `Emerging / نوظهور` / استانداردسازی‌نشده؛ ببینید: [فصل ۳ - تهدیدهای نوظهور](03-threat-landscape.md#تهدیدات-نوپدید-و-در-مرحله-پژوهش-خلاصه)

**راهنمای پیاده‌سازی (این راهنما)**
- [امنیت عامل‌ها](08-agentic-ai-security.md) (فصل ۸)

## اصل عملی

ابزارها باید کنترل‌های امنیتی را عملیاتی کنند، نه اینکه جایگزین تفکر امنیتی شوند. ابتدا تهدید و کنترل را بشناسید و سپس ابزار مناسب را انتخاب کنید.

### مراجع / نگاشت منبع

**راهنمای پیاده‌سازی (این راهنما)**
- [معیارهای انتخاب ابزار](#معیارهای-انتخاب-ابزار)
- [ضدالگوها](09-anti-patterns.md) (فصل ۹)

**نکات عملیاتی و محدوده**
- *نام ابزارهای تجاری در این فصل صرفاً جهت آشنایی و نمونهٔ هر دسته‌بندی است (نه تأییدیهٔ رسمی).*
