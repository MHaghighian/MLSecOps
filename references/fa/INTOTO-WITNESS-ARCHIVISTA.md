# معماری زنجیره تأمین in-toto، DSSE، Witness و Archivista

این راهنما نشان می‌دهد چگونه **بسته‌های شواهد انتشار MLSecOps (`Evidence Packs`)** با **چارچوب تأییدیه رمزنگاری‌شده (`Attestation`) `in-toto v1`** بنیاد `CNCF`، **پاکت `DSSE` (`Dead Simple Signing Envelope`)**، ابزار **Witness** (`in-toto/witness`) و **Archivista** (`in-toto/archivista`) در مراحل `CP 5`، `CP 7`، گیت پذیرش `CP 8 ↔ CP 9` و بازیابی خصوصی سوابق ممیزی ترکیب می‌شوند.

> **چرا این ابزارها را کنار `Sigstore` / `CycloneDX` به کار می‌بریم؟** امضای ساده مدل فقط به این سؤال جواب می‌دهد که *«چه کسی این فایل وزن را امضا کرده است؟»* در مقابل، ترکیب **in-toto + Witness + Archivista** ثابت می‌کند که *«دقیقاً کدام کامیت کد (`git`)، کدام ورودی‌ها (`material`)، کدام کد خروج ارزیابی (`command-run`)، چه بسته شواهدی (`CP 4/7/8`) و چه خروجی‌هایی (`product`) یک زنجیره مقاوم در برابر دستکاری را ساخته‌اند؛ آن هم بدون اینکه متادیتای اختصاصی مدل در یک لاگ شفافیت عمومی افشا شود.»*

---

## ۱. پشته رمزنگاری لایه‌بندی‌شده

| لایه | مشخصه / ابزار | فایل یا اسکیمای JSON در این مخزن | نقش |
|---|---|---|---|
| **لایه ۴: سیاست امضاشده + مخزن گراف** | **Witness** + **Archivista** (`witness run` / `witness verify`، `archivistactl`) | [`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json) · [راهنمای Witness](../../policies/fa/witness-README.md) | اجرای زنده گام‌ها را تأیید رمزنگاری می‌کند، پاکت‌های `DSSE` را در یک مخزن `GraphQL` + `blob` قابل جست‌وجو ایندکس می‌کند و پیوندهای چندگامی `material → product` را می‌سنجد |
| **لایه ۳: پاکت رمزنگاری** | **DSSE** (`payloadType: "application/vnd.in-toto+json"`) | [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json) · [`evidence-pack.dsse.example.json`](../../schemas/examples/intoto/evidence-pack.dsse.example.json) | بایت‌های `UTF-8` بیانیه را با استفاده از **PAE** (`DSSEv1 <len(type)> <type> <len(payload)> <payload>`) از طریق `Cosign`، کلیدهای فایلی، `Fulcio OIDC` یا `HSM` امضا می‌کند |
| **لایه ۲: پیوند بیانیه** | **in-toto Statement v1** (`https://in-toto.io/Statement/v1`) | [`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`evidence-pack.intoto.example.json`](../../schemas/examples/intoto/evidence-pack.intoto.example.json) | فیلد تغییرناپذیر `subject[].digest` (`ResourceDescriptor` با تطبیق سخت‌گیرانه بر اساس هش `SHA-256`) را به `predicateType` و `predicate` متصل می‌کند |
| **لایه ۱: محتوای کنترلی هوش مصنوعی** | **MLSecOps Evidence Pack** (مضامین `CycloneDX 1.6/1.7` + `MLS-*`) | [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) · [`policies/cp8_cp9_admission.rego`](../../policies/cp8_cp9_admission.rego) | گیت‌های ویژه هوش مصنوعی (`CP4` داده/RAG، `CP7` تیم قرمز / امتیاز ناهنجاری هم‌راستایی، پیوند هش `CP8 ↔ CP9`، `MCP09` و `E.1.8` `DDP/FSDP/RLHF`) را ثبت می‌کند |

---

## ۲. ساختارهای داده متعارف (راستی‌آزمایی‌شده در برابر مشخصات بالادستی)

### الف. `in-toto` Statement v1 (`spec/v1/statement.md` و `resource_descriptor.md`)

- فیلد `_type` **باید** دقیقاً `"https://in-toto.io/Statement/v1"` باشد.
- `subject` آرایه‌ای غیرتهی از اشیای `ResourceDescriptor` است. هر `ResourceDescriptor` **باید** فیلد **`digest`** (هگز حروف کوچک، مثل `sha256` یا `sha512`) داشته باشد. فیلدهای `name`، `uri`، `downloadLocation`، `mediaType` و `annotations` اختیاری‌اند. تطبیق منحصراً روی هش رمزنگاری‌شده تغییرناپذیر انجام می‌شود.
- فیلد `predicateType` برای بسته‌های شواهد `MLSecOps` مقدار `"https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` دارد.
- می‌توانید این ساختار را به‌صورت محلی با [`scripts/ai_security_scan.py`](../../scripts/README.md) بسازید:
  ```bash
  python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
  ```

### ب. پاکت DSSE و کدگذاری پیش‌احراز هویت (`PAE`)

به‌جای امضای مستقیم متن خام `JSON` با فاصله‌های متغیر، **DSSE** بایت‌های `UTF-8` مربوط به `Statement v1` را به‌صورت `Base64` درون `payload` در کنار `payloadType: "application/vnd.in-toto+json"` و `signatures[]` می‌پیچد. هم `Witness` و هم `Archivista` امضاها را دقیقاً روی توالی بایتی **DSSEv1 PAE** بررسی می‌کنند:

```text
DSSEv1 <byte_len(payloadType)> <payloadType> <byte_len(payload)> <payload_bytes>
```

برای تولید یک پاکت استاندارد امضانشده `DSSE` آماده برای امضا با `Witness`، `Cosign` یا `HSM`:

```bash
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```

### ج. مجموعه‌های Witness (`https://witness.dev/attestations/collection/v0.1`) و قالب سیاست

هنگام اجرای `witness run --step <name>`، ابزار `Witness` **تأییدگرهای (`attestors`)** تنظیم‌شده (`git`، `material`، `product`، `command-run`، `slsa`) را اجرا می‌کند و ادعاهای گردآوری‌شده را در یک بیانیه `DSSE` از نوع `in-toto` با `predicateType` برابر `"https://witness.dev/attestations/collection/v0.1"` بسته‌بندی می‌کند.

- در **سیاست JSON ابزار Witness** ([`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json))، هر گام فهرست `functionaries` مورد اعتماد (`publickey` / ریشه کلید)، شناسه‌های URI مربوط به `type` تأییدیه رمزنگاری‌شده و اسکریپت‌های `regopolicies[].module` **کدگذاری‌شده با `Base64`** را مشخص می‌کند. هر ماژول یک قاعده `deny[msg]` دارد که روی `JSON` همان زیرتأییدیه (`package commandrun`، `package git` و مانند آن) اجرا می‌شود.
- برای قبولی در راستی‌آزمایی، تمام مجموعه‌های `deny` باید **خالی** باشند و امضاهای رمزنگاری معتبر با یک `functionary` مورد اعتماد در کل زنجیره گسسته‌نشده هش‌های `material → product` تطابق داشته باشند.

### د. ذخیره‌سازی Archivista و کشف GraphQL (`in-toto/archivista`)

از آنجا که لاگ شفافیت عمومی `Rekor` در `Sigstore` هش‌ها و هویت امضاکنندگان را در سطح عمومی منتشر می‌کند (نگاه کنید به [هشدار محرمانگی فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md#منشأ-و-امضا))، سازمان‌هایی که مدل اختصاصی دارند می‌توانند یک نمونه خصوصی **Archivista** راه‌اندازی کنند (`ARCHIVISTA_ENABLE_GRAPHQL=TRUE` و `ARCHIVISTA_ENABLE_SQL_STORE=TRUE`):

| عملیات | رابط HTTP / CLI | یادداشت‌ها |
|---|---|---|
| **بارگذاری خودکار هنگام تکمیل گام** | `witness run ... --enable-archivista --archivista-server https://archivista.internal` | نشانی پیش‌فرض بالادستی `https://archivista.testifysec.io` است؛ در استقرارهای خصوصی بازنویسی کنید (`--archivista-headers "Authorization=Bearer ..."` برای احراز هویت) |
| **ذخیره دستی پاکت DSSE** | `archivistactl store <attestation.json>` یا `POST /v1/upload` | هش‌های سوژه (`Subject`) را در `SQL` ایندکس می‌کند، شیء خام `DSSE` را در `S3` یا فایل‌سیستم ذخیره می‌کند و `gitoid` پاکت را برمی‌گرداند |
| **پرس‌وجوی گراف منشأ** | `POST /query` GraphQL: `{ subjects { edges { node { name subjectDigests { algorithm value } } } } }` | به `witness verify` اجازه می‌دهد تمام گام‌های ساخت و ارزیابی بالادستی متصل به هش یک مدل را پیمایش کند |
| **دانلود / بسته آفلاین** | `archivistactl retrieve envelope <gitoid>` یا `GET /v1/download/{gitoid}` | راستی‌آزمایی در رجیستری‌های ایزوله (`air-gapped`) یا بایگانی انطباق را ممکن می‌کند |
| **راستی‌آزمایی در پذیرش `CP 9`** | `witness verify --policy policy-signed.json --publickey pub.pem --artifactfile model.safetensors --enable-archivista --archivista-server ...` | در کنار `conftest test --policy policies evidence-pack.json` برای گیت‌های معنایی هوش مصنوعی اجرا کنید |

---

## ۳. نگاشت سرتاسری دروازه‌های MLSecOps

1. **پیش از `witness run` (`CP 4` / `CP 5`):** مانیفست دیتاست‌ها، وزن‌های پایه مدل و پیکربندی‌ها با تأییدگر `material` در `Witness` و وضعیت کد منبع با `git` هش می‌شوند.
2. **در حین `witness run --step cp7-cp9-gate` (`CP 7`):** اسکن ایستا (`ai_security_scan.py`) و مجموعه‌های تیم قرمز (`Red Team`) با موفقیت اجرا می‌شوند؛ `command-run` مقدار جعل‌ناپذیر `exitcode == 0` را ثبت می‌کند و `product` از فایل‌های خروجی (شامل `JSON` بسته شواهد) هش می‌گیرد.
3. **در پذیرش `CP 8 ↔ CP 9`:**
   - بسته شواهد نهایی را در پاکت `DSSE` بپیچید (`--emit-dsse` یا امضاشده با `Witness`/`Cosign`) و در سرور خصوصی **Archivista** ذخیره کنید.
   - **هر دو** دستور را اجرا کنید: `witness verify` (اثبات یکپارچگی زنجیره رمزنگاری از `git`/`materials` تا چک‌پوینت و رد کد خروج غیرصفر) و `conftest test --policy policies` (اثبات `agentMisalignmentScore <= 0.15`، تطابق `boundToCp9Digest`، قفل‌کردن هش اسکیمای `MCP09` و ایزوله‌سازی کلاستر `E.1.8`).
