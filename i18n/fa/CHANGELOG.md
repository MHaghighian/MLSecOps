# فهرست تغییرات (Changelog)

تمام تغییرات مهم در **مدل مرجع و راهنمای عملی MLSecOps** در اینجا مستند شده‌اند.

## [منتشرنشده]

## [2.0.1] — 2026-12-23

### تغییریافته

- **بازنویسی کامل و روان مستندات فارسی (`fa`)** — نثر تمام ۴۶ فایل فارسی (`README.fa.md`، `GETTING-STARTED.fa.md`، فصل‌های `01–17`، `TABLE-OF-CONTENTS.md`، `references/fa/`، `policies/fa/`، `schemas/fa/`، `scripts/` و `i18n/fa/`) به فارسی روان، طبیعی و فنی بازنویسی شد؛ با حفظ کامل تمام سرفصل‌ها، انکرها، بلوک‌های کد و `Mermaid`، لینک‌ها، شناسه‌های کنترل و اعداد بنچمارک.
- **ساده‌سازی README و گردش‌کارهای CI** — حذف دو جدول تکراری مقایسه از `README.md`، `README.fa.md` و `README.zh.md` (با حفظ دیاگرام‌های تصویری سه‌زبانه و ارجاع به جداول مرجع)، حذف گردش‌کارهای تکراری و مسدودکنندهٔ `dco.yml` و `docs-check.yml` و به‌روزرسانی `CONTRIBUTING.md` و `DCO.md`.

## [2.0.0] — 2026-11-29

### افزوده‌شده

- **پروفایل انطباق با استانداردها (`MLS-*`)، `in-toto` v1 / DSSE / Witness / Archivista و بنچمارک کنترل‌شده** — افزودن `conformanceProfile` رسمی و قابل راستی‌آزمایی ماشینی (شناسه‌های کنترل `MLS-*` شامل `MLS-AG-03` در سطوح ۱ تا ۳) به `schemas/evidence-pack.schema.json`؛ بسته‌بندی بسته‌های شواهد (Evidence Packs) در قالب متعارف `https://in-toto.io/Statement/v1` + **DSSE (`application/vnd.in-toto+json`)** از طریق `schemas/mlsecops-attestation.v1.schema.json`، `schemas/dsse-envelope.v1.schema.json`، `--emit-intoto`، `--emit-dsse` و نمونه‌های `schemas/examples/intoto/`؛ افزودن خط‌مشی و گردش‌کار **Witness** (`in-toto/witness`) و **Archivista** (`in-toto/archivista`) ([`policies/witness/`](../../policies/fa/witness-README.md) و [`references/INTOTO-WITNESS-ARCHIVISTA.md`](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md))؛ افزودن نگاشت‌های کامل متقاطع به `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`، `CSA MAESTRO (L1–L7)`، `MITRE ATLAS`، `ISO/IEC 42001` و `NIST AI RMF` در [`references/STANDARDS-ALIGNMENT.md`](../../references/fa/STANDARDS-ALIGNMENT.md)؛ یکپارچه‌سازی کنترل‌های ملموس AISVS در اسکیماها، سیاست‌ها و اسکن ایستای MCP (`quantizationReEvaluated`، `metadataTagsImmutable`، `embeddingAnomalyQuarantineActive`، `samplingParamsBounded`، `skillsPinned`، `pdpTimeoutFailClosed`، `mcpLaunchConfigBound`، `mcpElicitationNoSecrets`، `senderConstrainedTokensRequired`، `rewardModelHackingChecked`، به‌همراه `MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`)؛ گسترش دامنه به خوشه‌های پیش‌آموزش توزیع‌شده `DDP`/`FSDP`/`RLHF`/`DPO` در `Appendix E.1.8` + `trainingClusterConfig` + قواعد Rego؛ و افزودن `scripts/eval_benchmark.py` + [`references/EVALUATION-BENCHMARK.md`](../../references/fa/EVALUATION-BENCHMARK.md) (`12/12` نرخ تشخیص در برابر حملات خصمانه، `0/6` نرخ مثبت کاذب، `1.438 ms` میانه تأخیر، `7/7` دقت خط‌مشی روی فیکسچرهای قطعی الگوهای CVE و نمونه‌های مجاز/چندزبانه).
- **`scripts/ai_security_scan.py` و `tests/test_ai_security_scan.py`** — اسکنر امنیتی ایستای سریع و بدون وابستگی خارجی با پیچیدگی O(header)/O(N) که موارد زیر را پوشش می‌دهد: قاچاق نویسه‌های نامرئی Unicode Tag / Bidi (ضمن حفظ ZWNJ/ZWJ مجاز)، مسموم‌سازی ابزار MCP پنهان‌شده با همگون‌سازی NFKC و کامنت‌های HTML، اجرای Shadow MCP با اجراگرهای بدون پین `npx`/`uvx`/`bunx`/`pnpx`/`pipx`/`docker`/`podman` و اجرای شل (با پشتیبانی از `mcpServers`، `servers` در VS Code، وایلدکاردهای `autoApprove`/`alwaysAllow`/`dangerouslySkipPermissions` و سایه‌گذاری بین‌نگاشتی)، SSRF ارجاع `$ref` راه‌دور (`MCP-REF-01`)، DoS اسکیما با تودرتویی عمیق/بیش‌ازحد بزرگ (`MCP-SCHEMADEPTH-01`)، فیلدهای اعتبارنامه/پرداخت در `requestedSchema` درخواست داده (Elicitation) MCP (`MCP-ELICIT-01`)، SSRF ده‌دهی/هشت‌دهی/شانزده‌دهی/IPv6، نقاط پایانی رمزنگاری‌نشده و اسرار درون‌خطی/URL، پین‌کردن و راستی‌آزمایی دستکاری ناگهانی (rug-pull) با `mcpSchemaHashes` متعارف (شامل `mcpTools` در بسته شواهد)، پیاده‌سازی ماشین مجازی انتزاعی پشته+حافظه با `pickletools` برای پروتکل‌های ۰ تا ۵ (شناسایی گجت‌های `MEMOIZE`/`BINGET`/`BINUNICODE8` و `asyncio`/`marshal` مربوط به `CVE-2025-10157`)، فایل‌های چندریختی (polyglot) ZIP، جعل نام فایل بین هدر محلی و مرکزی (`CVE-2025-1945`)، ناهنجاری‌های CRC-32 (`CVE-2025-10156`)، پیکل‌های آرشیوی مبدل بدون پسوند، فایل‌های `.py` در TorchScript، لایه `Lambda` در Keras، `auto_map` در HuggingFace / تزریق الگوی Jinja2 SSTI (دور زدن با `|attr()`)، پیمایش کراندار جفت کلید-مقدار باینری GGUF فراتر از ۶۴ کیلوبایت (`CVE-2024-34359`)، پیمایش مسیر `external_data` در ONNX با پردازش امن varint (`CVE-2024-5187`)، پیکل‌های شیء `.npy` در NumPy (`CVE-2019-6446`)، محافظ‌های پیوند نمادین و JSON معیوب، و اعتبارسنجی هم‌پوشانی/خروج از کران بافر Safetensors.
- **قواعد عمیق‌تر تشخیص Rego و کوبرنتیز** — فایل `policies/cp8_cp9_admission.rego` مالکین `sharedResponsibilityRecord`، دروازه‌های کمّی `CP7` (`agentMisalignmentScore <= 0.15`، `redTeamPhasesCompleted >= 4`)، داده شخصی/ابطال پشتیبان در `dataProvenance`، جداسازی TCP در `localRunnerConfig` (`E.1.7`)، `runtimeTelemetry.rawPromptLoggingDisabled`، `aisbom:unreadable` بدون حساسیت به بزرگی و کوچکی حروف، جلوگیری از فرمت اشتباه یا الگوریتم هش ضعیف‌تر از SHA-256 در `components` استاندارد CycloneDX با سازگاری چندمدلی، `intentGateEnabled` برای `ASI02`/`ASI03` در OWASP، `memoryProvenanceVerified` برای `ASI06`، `delegationDepthMax <= 4` برای `ASI07`/`ASI08`، محدودسازی نمونه‌برداری MCP و بررسی‌های SSRF/نقطه پایانی رمزنگاری‌نشده/سایه‌شدن `serverName` را اعمال می‌کند؛ فایل `policies/k8s/inference_workload.rego` موارد زیر را اضافه می‌کند: `--trust-remote-code`، توکن‌های محرمانه متنی ساده در متغیرهای محیطی و آرگومان‌های CLI، محافظت در سطح کانتینر در برابر بازنویسی `runAsUser: 0`/`runAsNonRoot: false`/`seccompProfile: Unconfined`/`procMount: Unmasked`/قابلیت‌های غیر از `NET_BIND_SERVICE`، محافظت LFI ریشه در `--allowed-local-media-path`، موارد `hostNetwork`/`hostPID`/`hostIPC`/`hostPath`/`hostPort`، احراز هویت غیرخالی `VLLM_API_KEY`/`--api-key` در `vLLM`، مسدودسازی افشای عمومی `Service` از نوع `LoadBalancer`/`NodePort`/`externalIPs`، ویژگی `readOnlyRootFilesystem` و `resources.limits.memory`.
- **نسخه‌های چندزبانه (FA / ZH)** — نسخه‌های کامل و هم‌تراز **فارسی (`fa`)** و **چینی ساده‌شده (`zh`)** با GitHub Pages چندزبانه (پیش‌فرض انگلیسی): `chapters-fa/`، `chapters-zh/`، `README.fa.md` / `README.zh.md`، `mkdocs.fa.yml` / `mkdocs.zh.yml`، `i18n/` و مستندات همراه محلی‌سازی‌شده برای schemas / policies / references.

### تغییریافته

- **بازساختاری تضمین کیفیت و کارایی** — بازطراحی `scripts/verify_repo.py` به پارس تک‌گذری HTML (حدود ۲ برابر گذرهای کمتر BeautifulSoup)، جستجوی پیش‌نرمال‌سازی‌شده `.mmd`، بررسی دقیق RFC-3339 `date-time` با کتابخانه استاندارد، همگام‌سازی نسخه در `CITATION.cff`/`mkdocs.yml`/`prepare_pages.py`، کشف خودکار `tests/`، و افزودن الگوی `minLength`/`timestamp` و فیلدهای `ASI02`/`ASI06`/انتقال MCP در `runtimeAgentConfig` داخل `schemas/evidence-pack.schema.json`.
- **ارتقای استاندارد ISO/IEC 27090:2026 به مبنای اصلی و مقایسه هم‌ترازان** — ارتقای **ISO/IEC 27090:2026** (*Cybersecurity — AI — Addressing security threats and compromises to AI systems*، بندهای `5–7` و پیوست‌های `Annexes A–C`) به‌عنوان خط مبنای فنی اصلی امنیت هوش مصنوعی، مقدم بر OWASP در نقاط هم‌پوشانی دامنه (در سراسر `README.md`، `GETTING-STARTED.md`، فصل‌های `1–12`، `14` و [پیوست فصل ۱۵](../../chapters-fa/15-conclusion-appendix.md#پیوست-ارجاع-متقابل-بندهای-isoiec-270902026))، ضمن معرفی `OWASP AI Exchange` به‌عنوان یک مرجع مکمل متن‌باز و افزودن جدول مقایسه شفاف و بخش محدودیت‌ها به `README.md`.
- **هم‌راستاسازی کامل مستندات مخزن** — افزودن [`scripts/README.md`](../../scripts/README.md) (مستندسازی تمام قواعد اسکنر `MCP-*`/`MODEL-*` و گردش‌کار راستی‌آزمایی)؛ گسترش جداول قواعد [`schemas/`](../../schemas/fa/README.md) (`evidence-pack.schema.md`، `evidence-pack.example.md`) و [`policies/`](../../policies/fa/README.md) (`cp8_cp9_admission.md`، `policies/k8s/README.md`)؛ به‌روزرسانی `README.md`، `GETTING-STARTED.md`، `CONTRIBUTING.md`، `DESIGN.md`، `SECURITY.md`، `GOVERNANCE.md`، `RELEASING.md`، `RELEASE_NOTES.md`، `RELEASE-INTEGRITY.md`، `releases/v1.4.0-RELEASE-BODY.md`، `releases/README.md`، قالب‌های PR/issue و فصل‌های ۵، ۷، ۸، ۱۱، ۱۲، ۱۶ و ۱۷ برای تطابق کامل با تمام اسکیماها، خط‌مشی‌ها و بررسی‌های ایستای اجرایی.
- **پاک‌سازی ریشه مخزن** — حذف `promotion/` (پیش‌نویس Medium خارج از دامنه درخت مدل مرجع)؛ انتقال دارایی‌های Search Console از `seo/` به `.github/seo/` (به‌روزرسانی Pages/`prepare_pages`/`inject_google_verification`/مانیفست/`RELEASING.md`)؛ نادیده‌گرفتن فایل‌های محلی باقی‌مانده ساخت `_log_*/`.

## [1.4.0] — 2026-11-25

### افزوده‌شده

- **ابطال نسخه پشتیبان / اسنپ‌شات پایگاه داده برداری** — نشت Embedding در فصل ۴: ابطال داده باید رپلیکاها، پشتیبان‌های سرد، اسنپ‌شات‌ها و کش‌ها را نیز پوشش دهد (تمایز طبقه‌بندی در برابر DLP شفاف‌سازی شد)؛ دستورالعمل بازنمایه‌سازی (Reindex Playbook) در فصل ۷ برای ابطال و پاک‌سازی کپی‌های آفلاین گسترش یافت.
- **Docker Model Runner / آرتیفکت‌های مدل OCI** — کنترل‌های لایه توزیع در فصل ۵؛ کارت معماری محلی توسعه‌دهنده در پیوست E.1.7 (+ `_e17.mmd`/`.png`)؛ اجراگرهای محلی سازگار با OpenAI در فصل ۱۲ (CP 7)؛ تمایز صریح DMR ≠ سرویس‌دهی کوبرنتیز در فصل ۱۶؛ ارجاعات متقابل فصل ۲ و فصل ۱۱ برای مدل تهدید و بهداشت Shadow AI.
- **`schemas/`** — اسکیمای JSON ماشین‌خوان بسته شواهد (`evidence-pack.schema.json`، Draft 2020-12، با مضامین هم‌راستا با CycloneDX 1.6/1.7) همراه با نمونه‌های `Agentic-MCP` (`evidence-pack.example.json`) و `Managed-API` (`evidence-pack.managed-api.example.json`)، به‌علاوه بخش‌های نوع‌دار `dataProvenance`، `localRunnerConfig` و `runtimeTelemetry`.
- **`policies/`** — نمونه‌های پذیرش OPA/Conftest (`cp8_cp9_admission.rego` + آزمون‌های واحد `cp8_cp9_admission_test.rego` + فیکسچرهای منفی) و مجموعه سخت‌سازی سرویس‌های (بارهای کاری) استنتاج کوبرنتیز (`policies/k8s/inference_workload.rego` + آزمون‌های واحد + فیکسچرهای YAML).
- **ابزارسازی و CI** — `dependency-audit.yml` (`pip-audit`)؛ `handbook-artifacts.yml` فایل‌های DOCX/PDF (به‌همراه هش‌ها) را بدون انتشار پیش‌ازموعد پیش‌نویس به تگ‌های `v*.*.*` پیوست می‌کند؛ `docs-check.yml` اسکیمای JSON را اعتبارسنجی کرده (`check-jsonschema` + `jsonschema`) و Conftest قفل‌شده با هش (Digest) SHA-256 (`v0.71.1`) را از طریق `scripts/verify_repo.py` اجرا می‌کند.
- **محتوا** — راهنمای CP8↔CP9 TOCTOU / پذیرش سخت؛ یادداشت زنجیره تأمین هدر باینری (فصل ۵)؛ استفاده مجدد KV بین‌مدلی (فصل ۷)؛ عامل به‌عنوان تهدید داخلی (فصل ۸)؛ یادداشت دفاع فعال SOC (فصل ۱۰)؛ بسته شواهد ماشین‌خوان (فصل ۱۱)؛ فازهای تیم قرمز GenAI (فصل ۱۲)؛ نقش‌های (Personas) OpenSSF و یادداشت نقشه راه PQC (فصل ۱۴)؛ اتصال خلاصه پذیرش (فصل ۱۶).

### تغییریافته

- **هویت و چارچوب‌بندی مدل مرجع** — بازموقعیت‌یابی پروژه در سراسر `README.md`، `GETTING-STARTED.md`، `GOVERNANCE.md`، `CONTRIBUTING.md`، `CITATION.cff`، `mkdocs.yml` (`site_name` و ناوبری کامل نوار کناری شامل بخش‌های `Reference Artifacts` و `Project`)، `.github/prepare_pages.py`، `scripts/build-docx.py`، `references/AARM-ALIGNMENT.md`، فصل ۱، فصل ۲، فصل ۱۵، `TABLE-OF-CONTENTS.md`، `RELEASING.md` و `promotion/` به‌عنوان **مدل مرجع و راهنمای عملی MLSecOps** (با حفظ مرزهای صریح *غیررسمی بودن از سوی OWASP/NIST/ISO/OpenSSF* و *نبودن به‌عنوان مشاوره حقوقی*).
- **قرارداد `Operational & scope notes`** — جایگزینی بلوک‌های `Author practical guidance` در سراسر فصل‌ها با `Operational & scope notes`، به‌روزرسانی قراردادهای ردیابی منبع در فصل ۱۵ و حذف سلب‌مسئولیت‌های تضعیف‌کننده.
- **سخت‌سازی `schemas/` و `policies/`** — اعمال شرط‌های `allOf` در Draft 2020-12 (`Managed-API` نیازمند `managedApiConfig.configSnapshotHash` است؛ دامنه‌های غیرمدیریت‌شده نیازمند `modelArtifact.sha256Digest` هستند؛ `Agentic-MCP` نیازمند `runtimeAgentConfig` با `killSwitchEnabled` و `scopedCredentialsRequired` است)؛ تغییر `policies/cp8_cp9_admission.rego` به `package main` (مطابق پیش‌فرض‌های CLI ابزار Conftest)، اعمال وضعیت‌های مسدودکننده `CP4`/`CP7`/`CP8`، بررسی فرمت هش (Digest) SHA-256 با عبارت باقاعده و `signatureMethod` غیرجایگزین، و بستن مسیرهای fail-open مقدار `undefined` (`metadata.systemScope`، `boundToCp9Digest`، `currentSchemaHash`، `scopedCredentialsRequired`).
- **`scripts/generate_release_manifest.py` و `scripts/build-docx.py`** — گسترش پوشش `SHA256SUMS` به `scripts/*.py`، `scripts/templates/README.md`، `assets/javascripts/*.js`، `promotion/*.md`، `releases/*.md`، `seo/*`، `.github/workflows/*.yml`، `.github/*.py`، `RELEASING.md` و `RELEASE_NOTES.md`؛ افزودن راستی‌آزمایی هش (Digest) SHA-256 برای دانلود قالب‌ها در `scripts/build-docx.py` و به‌روزرسانی نام‌گذاری خروجی پیش‌فرض به `MLSecOps-Reference-Model-v{version}.docx`.
- **نمودارها و خط لوله ساخت** — افزودن نمودار پیوست `E.1.7` (`_e17.mmd`/`.png`)، هم‌راستاسازی `_06.mmd`/`.png` با `CP4`/`CP7`/`CP8` -> `CP9`، افزودن پشتیبانی از حالت تاریک (`slate`) و `securityLevel: "strict"` در `assets/javascripts/mermaid-init.js` (حذف UTF-8 BOM)، حذف تکرار در رندر Mermaid+PNG در `.github/prepare_pages.py` و `scripts/build-docx.py`، و سخت‌سازی `handbook-artifacts.yml` (`--with-deps chromium` و `gh release upload`/`--draft`).
- **RELEASING / DESIGN / SECURITY / RELEASE-INTEGRITY** — هم‌راستاسازی خط‌مشی پیوست PDF/DOCX در CI در سراسر `README.md`، `RELEASE-INTEGRITY.md`، `releases/README.md` و `DESIGN.md`؛ به‌روزرسانی جدول نسخه‌های پشتیبانی‌شده `SECURITY.md` برای `v1.4.0`؛ نگه داشتن پایش وابستگی‌ها روی **`pip-audit`** (غیرفعال‌سازی PRهای خودکار Dependabot پس از #27/#35).

### رفع‌شده

- **اصلاحات گردش‌کار انتشار و تاریخچه** — اصلاح `.github/workflows/release.yml` (ارجاع نام فایل `SHA256SUMS.sigstore.json` و استخراج فهرست تغییرات محدود به تگ)، بازگردانی سرصفحه جاافتاده `## v1.1.0` در `RELEASE_NOTES.md`، بازگردانی مدخل جاافتاده `## v1.1.3` و اصلاح Zenodo DOI نادرست `v1.0.1` (`10.5281/zenodo.21206781`) در `releases/README.md`، و تنظیم `edit_uri: ""` در `mkdocs.yml`.
- **پیوندها، لنگرها، فهرست مطالب و ارجاعات متقابل** — نرمال‌سازی `--` به `-` در لنگرهای سرصفحه در `.github/prepare_pages.py`، اصلاح پیوندهای شکسته داخلی/خارجی در سراسر فصل‌ها و مستندات، تکمیل `TABLE-OF-CONTENTS.md`، قرار دادن پیوست `E.1.7` پیش از مراجع `E.1` و افزودن نگاشت YAML-به-JSON در `E.4` در فصل ۱۷، همگام‌سازی `RELEASING.md` و `README.md`، و رفع ناهماهنگی‌های محتوایی در فصل‌های ۱، ۱۱، ۱۲، ۱۵ و ۱۶.

## [1.3.0] — 2026-10-22

### افزوده‌شده

- **پروفایل سایبری هوش مصنوعی NIST (IR 8596 iprd)** — نگاشت پروفایل انجمن CSF 2.0 برای مضامین امن (Secure): بخش فصل ۱۱، کارت پیوست فصل ۱۵، یادداشت AI SBOM/`GV.SC-02` در فصل ۵، AI NHI/حداقل دسترسی (`PR.AA`) در فصل ۸، چهار کلاس ترافیک هوش مصنوعی + فراداده IR (مجموعه داده/فراپارامترها) و CTI دانشگاهی (`ID.RA-02`) در فصل ۱۰. به‌صراحت به‌عنوان پیش‌نویس اولیه برچسب‌گذاری شده — ادعای گواهی‌نامه نیست.
- **فصل ۱۲ L6** — شفاف‌سازی تفاوت NeMo Guardrails در برابر Meta Llama Guard در برابر Guardrails Hub LlamaGuard7B (مخزن هاب بایگانی‌شده).

### تغییریافته

- **عبارت‌بندی تصمیم انتشار** — یکسان‌سازی در سراسر README، Getting Started، فصل‌های ۱ تا ۲، فصل ۶ و پیوست E: تصمیم‌های انتشار مسدودکننده در مراحل **4, 7, 8** (مرحله 7 در سطح ۲+)؛ نقطه بازرسی اجباری یکپارچگی در مرحله **9** پیش از ذخیره‌سازی/استقرار (به‌عنوان چهارمین «تصمیم انتشار» هم‌نوع ادغام نمی‌شود).
- **SOC / حریم خصوصی خط مبنا** — هم‌مکان‌سازی مدیریت حریم خصوصی-آگاه پرامپت/پاسخ با تله‌متری MUST (خط مبنای حداقلی فصل ۶، اولویت‌بندی SOC و «فقط سه کنترل» در فصل ۱۰).
- **اصلاحات ناوبری** — فهرست مطالب فصل ۷ (حذف تکرار MCP؛ افزودن راستی‌آزمایی LLM)؛ اصلاح لنگرهای داخلی سطح ۱ و ربودن توان محاسباتی هوش مصنوعی (AI Compute Hijacking).
- **شفافیت دامنه** — کتابچه راهنما ≠ محصول بسته‌بندی‌شده CI (Getting Started + یادداشت مرجع پیاده‌سازی در README).
- **وابستگی‌ها** — غیرفعال‌سازی Dependabot (حذف `.github/dependabot.yml`)؛ پیگیری دستی ارتقای Action/pip از طریق PRهای نگه‌دارندگان.
- **بهترین رویه‌های OpenSSF** — کسب نشان‌های [Passing](https://www.bestpractices.dev/projects/15668) (Metal) و [baseline-2](https://www.bestpractices.dev/projects/15668)؛ README هر دو نشان را جداگانه جایگذاری می‌کند. از Scorecard عمداً استفاده نشده است (کتابچه مستندات).
- **آمادگی Baseline-2** — DCO (`DCO.md` + بررسی PR)، مستندات وابستگی/ساخت در `CONTRIBUTING.md`، اعضا/نقش‌ها در `GOVERNANCE.md`، `DESIGN.md`، یکپارچگی انتشار (`RELEASE-INTEGRITY.md` + اسکریپت مانیفست + `SHA256SUMS` امضاشده در گردش‌کار Create Release)، و گسترش `SECURITY.md` (افشای عمومی CVD، اسرار، ارزیابی امنیتی مخزن).

### شفاف‌سازی‌شده (همان نسخه — بازبینی ابهام خوانندگان)

- **Getting Started** — کارت اصطلاحات (CP در برابر Level در برابر Evidence Pack)، ترتیب چارچوب‌ها، مسیرهای نقشی (هر کدام ۵ پیوند)، تفکیک خط مبناهای Level 1 در برابر Level 2+ تا الزام MUST محیط تولید با مبنای پایه آمیخته نشود.
- **ترتیب CP8 در برابر CP9** — اصلاح نمودار جریان/جدول پیوست E.2 (تصمیم‌های انتشار → نقطه بازرسی یکپارچگی → استقرار)؛ هم‌راستاسازی کارت تصمیم فصل ۶ و عبارت‌بندی Stage→control-point؛ و مثال‌های خط‌مشی فصل ۱ / README / فصل ۲ / فصل ۱۱.
- **واژه‌نامه** — `Control point`، `Release decision`، `Integrity checkpoint`، `Maturity Level`؛ `Baseline` (سنجه) ≠ خط مبنای حداقلی امنیتی.
- **NeMo / Llama Guard / Hub** — تمایز سه‌گانه در جداول مرور سریع فصل ۱۲ + فهرست ابزارهای فصل ۱۵.
- **نگاشت NIST IR 8596** — مقدمه قوی‌تر برای iprd / عدم ادعای گواهی‌نامه؛ ردیف انتشار شامل CP7؛ جداسازی CP9 از مضامین Evidence Pack/AI-BOM.
- **نمونه پرشده بسته شواهد** — مثال RAG مدیریت‌شده در پیوست E.4.
- **کنترل‌های آغازین / جداول سطح فصل ۱۴** — جایگزین API مدیریت‌شده برای CP 9؛ ابهام‌زدایی فهرست مطالب از برچسب‌های تکراری «Secure by design» / «Practical principle».

### ارجاع‌دهی (Citation)

- استناد از طریق DOI مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) تا زمان صادر شدن DOI اختصاصی نسخه برای v1.3.0.

## [1.2.1] — 2026-08-15


### تغییریافته

- **ارجاع‌دهی / Zenodo** — DOI نسخه [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241) برای v1.2.1 (DOI مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)).

- **نمودارها** — بازگردانی بلوک‌های درون‌خطی Mermaid از `assets/diagrams/source/*.mmd` در کنار تصاویر جایگزین PNG (۲۹ نمودار)؛ فعال‌سازی رندر Mermaid در صفحات MkDocs. نمودارهای `_10`–`_21` پیوست E همچنان SVG/PNG-محور باقی می‌مانند (بدون `.mmd`).

## [1.2.0] — 2026-08-15

### تغییریافته

- **ارجاع‌دهی / Zenodo** — DOI نسخه [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726) برای v1.2.0 (DOI مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)).

- **مثال C در پیوست E.7.3** — تعمیق معماری امنیت در طراحی (Secure by Design): احراز هویت caller→engine (نه «به GPU»)؛ مجوزدهی مسیر سرویس در دروازه؛ `cache_salt` در vLLM **بازنویسی‌شده توسط دروازه** (`CVE-2025-46570` / ≥ 0.9.0)؛ فهرست سفید safetensors همراه با ModelScan برای فرمت‌های قدیمی؛ پذیرش fail-closed + Kyverno HA؛ پیوند LoRA↔`base_model_digest`؛ ظرافت عبارت‌بندی MIG در کوبرنتیز در برابر VM؛ نبودن MPS به‌عنوان جداسازی؛ نکته فنی NVIDIA در LeftoverLocals + بهداشت KV/VRAM؛ چرخه عمر اعتبارنامه؛ تله‌متری بدون پرامپت‌های خام. بازتولید نمودارهای `_16`–`_18`.

- **پیوست E.7.3 / فصل ۷ — شکست اعتماد بین دروازه و کش پیشوند** — کلید موتور ≠ PEP مستأجر؛ حذف `cache_salt` ⇒ اشتراک‌گذاری سراسری حتی در vLLM ≥ 0.9.0؛ salt پایدار (نه به ازای هر درخواست) و بازنویسی‌شده توسط دروازه؛ جداسازی استفاده مجدد ≠ جداسازی ظرفیت؛ ترجیح هش پیشوند امن-رمزنگاری روی رپلیکاهای مشترک. منابع: مستندات prefix-caching در vLLM، RFC #16016 برای cache-salting، `CVE-2025-46570`.

## [1.1.3] — 2026-07-26

### افزوده‌شده

- **فصل ۷ — امنیت کش KV** — مقدمه‌ای بر کش KV ترنسفورمر (نه یک محصول جداگانه هوش مصنوعی)؛ تهدیدهای بازسازی مستقیم (Inversion / Collision / Injection، **KV-Cloak**) در برابر کانال جانبی زمان‌بندی پیشوند بین‌مستأجری (**PromptPeek**)؛ ارتباط با Cache-Augmented Generation (`CAG`) و کنترل‌های کش ماندگار؛ جدول کنترل با برچسب بلوغ؛ پیوندهای متقابل از بخش‌های چندمستأجری، پیوست E.1.3 و جداسازی GPU در فصل ۱۶. استنادها: Luo و همکاران NDSS 2026، Wu و همکاران NDSS 2025، Chan و همکاران 2024 (`CAG`).
- **پیوند سایت / نگه‌دارنده** — پیوند پاورقی و صفحه اصلی سایت مستندات به [mhsec.me](https://mhsec.me).

## [1.1.2] — 2026-07-25

### افزوده‌شده

- **فصل ۷ — دفاع‌های تزریق پرامپت: از فیلترها تا معماری** — لایه‌های دفاعی L0–L3 (فیلتر زمان اجرا، سلسله‌مراتب دستورالعمل، spotlighting، الگوهای Dual-LLM / ساختاری، IFC/قابلیت)؛ استناد به Wallace و همکاران (2024)، Hines و همکاران (2024)، Willison (2023)، Debenedetti و همکاران CaMeL (2025)، الگوهای طراحی Beurer-Kellner و همکاران (2025)، Costa و همکاران FIDES (2025)، AgentDojo (2024).
- **بخش‌های امنیت در طراحی (فصل‌های ۱، ۴، ۷، ۸)** — پیش‌فرض‌های مجوزدهی و کانال خروجی تکمیل‌کننده لایه‌های دفاعی تزریق پرامپت: اصل موضوع فرض تزریق و مجوزدهی خارج از مدل (فصل ۱)؛ الگوی نبود اعتبارنامه مستقیم انبار داده / سرویس مجوزدهنده (فصل ۴)؛ انتشار هویت با عایق‌سازی اعتبارنامه، محدودیت‌های پارامتر تحت کنترل مدل، پیش‌فیلتر RLS درون‌مستأجری انبار برداری و رندر بدون خروج داده (فصل ۷)؛ عامل هرگز دامنه خود را انتخاب نمی‌کند (هویت نیابتی / NHI)، عایق‌سازی اعتبارنامه در مرز ابزار، سطح تأیید هدایت‌شده توسط ارکستراتور و خودمختاری محدودشده ساختاری (فصل ۸)؛ ردیف مدل دسترسی RLS درون‌مستأجری پیوست E.1.1 و ردیف هویت/دسترسی داده E.1.4؛ بازگردانی عنوان فصل ۸ در TOC. نگاشت‌شده به OWASP `LLM01`/`LLM02`/`LLM06`/`LLM08`، OWASP Top 10 for Agentic Applications (`ASI02`/`ASI03`/`ASI08`/`ASI09`)، OWASP Non-Human Identities Top 10، RFC 8693، MITRE ATLAS، CSA AARM و EchoLeak (`CVE-2025-32711`). ([PR #5](https://github.com/MHaghighian/MLSecOps/pull/5) توسط [@ariangh001](https://github.com/ariangh001))
- **برچسب‌های بلوغ ابزار** (`Mature` / `Emerging` / `Research/Lab`) در جداول MCP/دروازه فصل‌های ۱۱–۱۲؛ بیان کنترل MCP بسته شواهد به‌عنوان قابلیت (گزارش اسکن ایستا)، نه نام یک محصول واحد.

### تغییریافته

- لایه‌های دفاعی عامل فصل ۸ و ضدالگوهای فصل ۹: رویکرد دفاع در برابر تزریق مبتنی بر تشخیص صرف به چالش کشیده شد؛ پیوست E.1.4 / قالب مدل تهدید هم‌راستا شدند.
- کتاب‌شناسی فصل ۱۵ و چک‌لیست محیط تولید برای مراجع تزریق پرامپت در سطح طراحی و عبارت‌بندی قابلیت اسکن MCP به‌روزرسانی شدند.

### رفع‌شده

- **URLهای GitHub Pages / نقشه سایت** — پس از تغییر نام حساب، `site_url`، `robots.txt` و پیوندهای مستندات اکنون از `https://mhaghighian.github.io/MLSecOps/` استفاده می‌کنند (میزبان قدیمی `l4tr0d3ctism.github.io` خطای 404 می‌داد و خوانش نقشه سایت در Search Console را خراب کرده بود).

## [1.1.1] — 2026-07-16

### رفع‌شده

- **بازگردانی بلوک‌های ارجاع Issue #1** — گسترش مجدد خطوط فشرده‌شده `> *Refs - …*` از PR #3 به بلوک‌های `### References / Source mapping` به ازای هر بخش در سراسر فصل‌های ۱ تا ۱۷، با حفظ شناسه‌های اصلاح‌شده چارچوب و محتوای آن بازبینی.

### تغییریافته

- ادغام بازبینی انجمن ([PR #3](https://github.com/MHaghighian/MLSecOps/pull/3) توسط [@Ali-Razmjoo](https://github.com/Ali-Razmjoo)): اصلاحات استناد (شناسه‌های ATLAS/OWASP)، شفاف‌سازی‌های دامنه، عبارت‌بندی بسته شواهد / بلوغ، نام‌گذاری Stage 3، مثال عملی فصل ۶ و ویرایش‌های مرتبط فصل‌ها.
- **بسته‌بندی انتشار** — PDF و DOCX دیگر به انتشارهای گیت‌هاب پیوست نمی‌شوند و از سایت پیوند داده نمی‌شوند؛ در صورت نیاز به‌صورت محلی با `scripts/build-docx.py` تولید کنید.

### حذف‌شده

- **GUIDE-SUMMARY.md** و پیوندها/ناوبری خلاصه مرتبط از README، GETTING-STARTED، MkDocs و GitHub Pages.
- پیوندهای دانلود **PDF / DOCX** ازپیش‌ساخته از README، Getting Started و صفحات انتشار (اسکریپت ساخت باقی می‌ماند).

### افزوده‌شده

- **[references/AARM-ALIGNMENT.md](../../references/fa/AARM-ALIGNMENT.md)** — نگاشت تکمیلی به CSA AARM (Autonomous Action Runtime Management)؛ پیوندها از فصل ۸ و GETTING-STARTED.

## [1.1.0] — 2026-07-11

### افزوده‌شده

- **ردیابی‌پذیری به ازای هر بخش (Issue #1)** — بلوک‌های `References / Source mapping` روی هر بخش اصلی `##` در سراسر فصل‌های ۱ تا ۱۷؛ [قرارداد ردیابی‌پذیری](../../chapters-fa/15-conclusion-appendix.md#قرارداد-ردیابی-و-نگاشت-منابع) در فصل ۱۵؛ به‌روزرسانی انتظارات CONTRIBUTING/GOVERNANCE.
- **یکپارچه‌سازی OWASP AI Exchange** — موقعیت‌یابی تکمیلی و نگاشت منبع به ازای هر بخش در موارد کاربردی: رابطه با Exchange در فصل ۱؛ موجودی AI + گردش‌کار ریسک در فصل ۲؛ رده‌بندی مسموم‌سازی + مسیرهای سرقت مدل در فصل ۵؛ سه دسته آزمون در فصل ۶؛ داده‌های تقویت، تزریق پایین‌دستی، شکاف‌های راستی‌آزمایی در فصل ۷؛ ارجاع متقابل جدول تناوبی در فصل ۱۲؛ انتخاب‌گر منبع در `GETTING-STARTED.md`؛ استناد Exchange در فصل ۱۵.
- **فصل ۱ — چرا این راهنما اهمیت دارد** — ارزش پیشنهادی صریح برای خواننده، دستاوردهای یادگیری و نکات کلیدی عملی ([Issue #2](https://github.com/MHaghighian/MLSecOps/issues/2)).
- **فصل ۱ — راهنما در یک نگاه** — مخاطبان، هدف، خروجی‌ها و خلاصه دامنه پس از چکیده.

### تغییریافته

- **فصل ۱** — صیقل‌کاری مقدمه: جمله انتقالی، تقسیم بندها، سرآغاز چرخه عمر، اصلاحات نگارشی بر اساس بازبینی انجمن.
- **فصل‌های ۱–۱۷** — ممیزی نگاشت منبع چارچوب‌ها: هم‌راستاسازی شناسه‌های OWASP LLM/ML Top 10، تکنیک‌های MITRE ATLAS، NIST AI RMF، ISO/IEC 42001، OpenSSF و پیوندهای ماندگار OWASP AI Exchange با موضوعات بخش‌ها.
- **GETTING-STARTED.md** — شروع سریع (۵ دقیقه)، مسیر *تازه‌وارد در امنیت هوش مصنوعی؟*، تغییر نام بخش خط مبنای محیط تولید، *چه زمانی از این راهنما در برابر OWASP AI Exchange استفاده کنیم*.
- **TABLE-OF-CONTENTS.md** — مدخل‌های فصل ۱ برای *چرا این راهنما اهمیت دارد* و *این راهنما چه می‌افزاید*؛ قرارداد ردیابی‌پذیری؛ بخش‌های مرتبط با Exchange (فصل‌های ۱–۲، ۵–۷، ۱۲).
- **فصل ۷** — حذف بلوک تکراری تقویت داده زیر امنیت ورود داده (فقط ارجاع متقابل).
- **فصل ۱۲ / پیوست B فصل ۱۵** — همگام‌سازی جدول MITRE ATLAS (`AML.T0066`، `AML.T0034`).
- **فصل ۱۳** — مطالعه موردی LangChain: افزودن CVE-2025-68664 در کنار CVE-2025-27520.
- **prepare_pages.py** — بازنویسی پیوندهای لنگردار `GETTING-STARTED.md#…` برای MkDocs؛ بنر شاخص سایت v1.1.0.
- **README.md** — OWASP AI Exchange در فهرست چارچوب‌ها؛ پیوندهای نسخه و دانلود v1.1.0.
- هم‌راستاسازی رشته‌های نسخه به **v1.1.0** در سراسر فصل ۱، TOC، README، CITATION.cff، CONTRIBUTING، GOVERNANCE، SECURITY، RELEASE_NOTES و README انتشارها.

## [1.0.1] — 2026-07-05

### افزوده‌شده

- **Zenodo DOI** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781) برای استناد بلندمدت.
- **انتشار بایگانی Zenodo** — بدون تغییر در محتوای راهنما؛ پس از یکپارچه‌سازی GitHub–Zenodo، DOI را صادر می‌کند.

## [1.0.0] — 2026-07-05

### افزوده‌شده

- **انتشار گیت‌هاب v1.0.0** همراه با DOCX و PDF (`MLSecOps Practical Reference Guide`).
- ویرایش‌های چاپی هم‌راستا با منبع مارک‌داون (۱۶ فصل + پیوست E).
- **دارایی‌های PNG نمودارها** در `assets/diagrams/` (۲۶ خروجی ایستای Mermaid).

### تغییریافته

- ارتقای نسخه از **v0.1.2** (بتای عمومی) به **v1.0.0** — دامنه محتوا برای استناد تثبیت شد.
- هم‌راستاسازی README، TOC و بنر سایت با v1.0.0.

## [0.1.2] — 2026-07-05

### افزوده‌شده

- سایت مستندات **GitHub Pages**: https://mhaghighian.github.io/MLSecOps/ (MkDocs Material، Mermaid).
- بازساختاری README بتای عمومی: شروع کار، دانلودها، بازخورد انجمن، مستندات انتشارها.
- [GETTING-STARTED.md](../../GETTING-STARTED.fa.md)، [RELEASING.md](https://github.com/MHaghighian/MLSecOps/blob/main/RELEASING.md)، [releases/README.md](https://github.com/MHaghighian/MLSecOps/blob/main/releases/README.md).
- **فصل ۱۶** مرجع استقرار کوبرنتیز.
- **پیوست E: مرجع پیاده‌سازی** — کارت‌های معماری، ماتریس تصمیم، قالب مدل تهدید، قالب بسته شواهد، دفترچه‌های راهنما، ماتریس کنترل اصلی.
- **نحوه استفاده از این راهنما** (فصل ۱) و شروع سریع نقش‌محور (README، سایت مستندات).
- **مرجع امنیت سرویس‌های هوش مصنوعی مدیریت‌شده** (فصل ۲) و چک‌لیست **پیوست D** همراه با فیلدهای بسته شواهد.
- **اولویت ۲ فصل عامل‌ها:** چرخه فکر–عمل، دستکاری گفتگو، مدل خروج غیرمجاز داده، لایه‌های دفاعی، چرخه عمر امن، KPIها.
- **رویکرد راستی‌آزمایی LLM** (فصل ۷) تکمیل‌کننده OWASP LLMSVS.
- **موقعیت‌یابی:** *MLSecOps Practical Reference Guide*؛ **این راهنما چه می‌افزاید** در فصل ۱ و نتیجه‌گیری نهایی (چهار مشارکت عملیاتی).
- گردش‌کارهای GitHub Actions: `pages.yml`، `release.yml` دستی (v1.0+).

### تغییریافته

- README: پیوند سایت زنده مستندات؛ به‌روزرسانی مستندات مشارکت‌کنندگان و حاکمیت.
- سایت MkDocs در CI از `chapters-en/` ساخته می‌شود (حذف درخت `docs/` کامیت‌شده).
- **فصل ۳** فشرده‌سازی شد: تهدیدهای اثبات‌شده ابتدا؛ موضوعات نوظهور در جدول خلاصه (~۴۵۰ → ~۱۷۰ خط).
- دستورهای ابزار فصل ۱۲ به‌عنوان پیوست اختیاری برچسب‌گذاری شدند؛ یادداشت مطالعه فصل ۱۲: نگاشت اصلی در برابر پیوست اختیاری CLI.
- حذف پوشه `examples/`؛ فصل ۱۶ فقط به مراجع بالادستی فروشندگان اشاره می‌کند.
- هم‌راستاسازی متن README، TOC و استناد با موقعیت‌یابی Practical Reference Guide.

### رفع‌شده

- یکسان‌سازی اصطلاحات چرخه عمر در سراسر فصل‌های ۱، ۶، ۹، ۱۱، ۱۵، ۱۶ (`control points`، `release decisions`، `Integrity and Provenance`).
- ترتیب پیوست‌ها در فصل ۱۵ (A → B → D).

## [0.1.1] — 2026-06-21

### رفع‌شده

- مدل متعارف **دروازه خط‌مشی** (مراحل ۴، ۷، ۸) در برابر نقطه بازرسی یکپارچگی (مرحله ۹)؛ رفع تناقض‌های خط مبنای حداقلی.
- نگاشت **OWASP LLM04** در برابر **LLM08** برای مسموم‌سازی پیکره بازیابی/RAG (پیوست A، جدول ادعاها).
- نگاشت کرم هوش مصنوعی در **MITRE ATLAS** (نبود شناسه ۱:۱ جعلی با مسموم‌سازی حافظه).
- تعدیل ادعاهای بیش‌ازحد غیراستاندارد در نتیجه‌گیری؛ شفاف‌سازی رابطه **OpenSSF** (راهنمای مستقل و غیروابسته).
- استنادهای مطالعات موردی و برچسب‌های **Documented incident** در برابر **Illustrative pattern**.
- حذف ارجاع به ابزار تأییدنشده (`BlackVault`)؛ بخش حریم خصوصی/GDPR برای ثبت پرامپت؛ بخش‌های Feature Store، LoRA/PEFT، MCP.
- معیارهای سطح بلوغ ۳ (فرآیندمحور، نه «صفر حادثه»)؛ کادر اخلاق در فصل ۳.

### افزوده‌شده

- `examples/evidence-pack-schema.json` — اسکیمای آغازین بسته شواهد.
- `GOVERNANCE.md`، `CHANGELOG.md`.

## [0.1.0] — 2026-06

پیش‌نویس عمومی اولیه: ۱۵ فصل، سایت MkDocs، نگاشت تهدید/کنترل، نقشه راه بلوغ.
