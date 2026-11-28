# معماری زنجیره تأمین in-toto، DSSE، Witness و Archivista

این راهنما مستند می‌سازد که چگونه **بسته‌های شواهد انتشار MLSecOps (MLSecOps Release Evidence Packs)** به‌طور یکپارچه با **چارچوب تصدیق in-toto v1** بنیاد CNCF، **DSSE (`Dead Simple Signing Envelope`)**، **Witness** (`in-toto/witness`) و **Archivista** (`in-toto/archivista`) در سراسر `CP 5`، `CP 7`، پذیرش `CP 8 ↔ CP 9` و بازیابی خصوصی ممیزی ترکیب می‌شوند.

> **چرا آن‌ها را با Sigstore / CycloneDX ترکیب کنیم؟** امضای استاندارد مدل به این پرسش پاسخ می‌دهد که *«چه کسی این فایل وزن را امضا کرده است؟»*؛ **in-toto + Witness + Archivista** به این پرسش پاسخ می‌دهند که *«دقیقاً کدام کامیت منبع (`git`)، ورودی‌ها (`material`)، کد خروج ارزیابی (`command-run`)، بسته شواهد (`CP 4/7/8`) و خروجی‌ها (`product`) یک زنجیره مقاوم در برابر دستکاری را تشکیل داده‌اند — بدون آنکه فراداده‌های اختصاصی مدل به یک لاگ شفافیت عمومی نشت کند.»*

---

## ۱. پشته رمزنگاری لایه‌بندی‌شده

| لایه | مشخصه / ابزار | آرتیفکت / طرح‌واره در این مخزن | نقش |
|---|---|---|---|
| **لایه ۴: سیاست امضاشده + مخزن گراف** | **Witness** + **Archivista** (`witness run` / `witness verify`، `archivistactl`) | [`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json) · [راهنمای Witness](../../policies/fa/witness-README.md) | اجرای زنده گام‌ها را تصدیق می‌کند، پاکت‌های DSSE را در یک مخزن GraphQL + blob قابل پرس‌وجو نمایه‌سازی می‌کند، و پیوندهای چندگامی `material → product` را راستی‌آزمایی می‌نماید |
| **لایه ۳: پاکت رمزنگاری** | **DSSE** (`payloadType: "application/vnd.in-toto+json"`) | [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json) · [`evidence-pack.dsse.example.json`](../../schemas/examples/intoto/evidence-pack.dsse.example.json) | بایت‌های UTF-8 بیانیه را با استفاده از **PAE** (`DSSEv1 <len(type)> <type> <len(payload)> <payload>`) از طریق Cosign، کلیدهای فایلی، Fulcio OIDC یا HSM امضا می‌کند |
| **لایه ۲: پیوند بیانیه** | **in-toto Statement v1** (`https://in-toto.io/Statement/v1`) | [`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`evidence-pack.intoto.example.json`](../../schemas/examples/intoto/evidence-pack.intoto.example.json) | `subject[].digest` تغییرناپذیر (`ResourceDescriptor`، منطبق‌شده اکیداً بر اساس digest) را به `predicateType` + `predicate` پیوند می‌دهد |
| **لایه ۱: محمول کنترلی هوش مصنوعی** | **MLSecOps Evidence Pack** (مضامین `CycloneDX 1.6/1.7` + `MLS-*`) | [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) · [`policies/cp8_cp9_admission.rego`](../../policies/cp8_cp9_admission.rego) | دروازه‌های ویژه هوش مصنوعی (`CP4` داده/RAG، `CP7` تیم قرمز/ناهنجاری هم‌راستایی، پیوند digest `CP8 ↔ CP9`، `MCP09`، `E.1.8` `DDP/FSDP/RLHF`) را ثبت می‌کند |

---

## ۲. ساختارهای داده متعارف (راستی‌آزمایی‌شده در برابر مشخصات بالادستی)

### الف. `in-toto` Statement v1 (`spec/v1/statement.md` و `resource_descriptor.md`)

- `_type` **باید** برابر `"https://in-toto.io/Statement/v1"` باشد.
- `subject` یک آرایه غیرتهی از اشیای `ResourceDescriptor` است. هر `ResourceDescriptor` **باید** شامل **`digest`** (هگز حروف کوچک، برای مثال `sha256`، `sha512`) باشد؛ `name`، `uri`، `downloadLocation`، `mediaType` و `annotations` فراداده‌های اختیاری هستند. تطبیق اکیداً بر پایه digest رمزنگاری تغییرناپذیر متکی است.
- `predicateType` برای بسته‌های شواهد MLSecOps از `"https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` استفاده می‌کند.
- به‌صورت محلی با [`scripts/ai_security_scan.py`](../../scripts/README.md) تولید کنید:
  ```bash
  python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
  ```

### ب. پاکت DSSE و کدگذاری پیش‌احراز هویت (`PAE`)

به‌جای امضای مستقیم فضاهای خالی JSON خام، **DSSE** بایت‌های UTF-8 مربوط به `Statement v1` را به‌صورت Base64 درون `payload` در کنار `payloadType: "application/vnd.in-toto+json"` و `signatures[]` بسته‌بندی می‌کند. هم Witness و هم Archivista امضاها را بر روی توالی دقیق بایت **DSSEv1 PAE** راستی‌آزمایی می‌کنند:

```text
DSSEv1 <byte_len(payloadType)> <payloadType> <byte_len(payload)> <payload_bytes>
```

صدور یک پوشش متعارف امضانشده DSSE آماده برای امضا با Witness / Cosign / HSM:

```bash
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```

### ج. مجموعه‌های Witness (`https://witness.dev/attestations/collection/v0.1`) و قالب سیاست

در حین اجرای `witness run --step <name>`، Witness **تصدیق‌گرهای (attestors)** پیکربندی‌شده (`git`، `material`، `product`، `command-run`، `slsa`) را اجرا کرده و ادعاهای گردآوری‌شده را درون یک بیانیه DSSE از نوع in-toto می‌پیچد که `predicateType` آن `"https://witness.dev/attestations/collection/v0.1"` است.

- در یک **سیاست JSON مربوط به Witness** ([`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json))، هر گام `functionaries` مورد اعتماد (`publickey` / ریشه کلید) و URIهای `type` تصدیق مورد نیاز را به همراه اسکریپت‌های `regopolicies[].module` **کدگذاری‌شده با Base64** فهرست می‌کند که یک قاعده `deny[msg]` را تعریف می‌کنند تا در برابر JSON آن زیرتصدیق (`package commandrun`، `package git` و غیره) ارزیابی شود.
- قبولی در راستی‌آزمایی نیازمند مجموعه‌های **خالی** `deny` به‌علاوه امضاهای رمزنگاری معتبر منطبق با یک functionary مورد اعتماد در سراسر digestهای گسسته‌نشده `material → product` است.

### د. ذخیره‌سازی Archivista و کشف GraphQL (`in-toto/archivista`)

از آنجا که لاگ‌های شفافیت عمومی `Rekor` در Sigstore هش‌ها و هویت امضاکنندگان را به‌صورت جهانی افشا می‌کنند (نگاه کنید به [هشدار محرمانگی فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md#منشأ-و-امضا))، سازمان‌های ML اختصاصی می‌توانند یک نمونه خصوصی **Archivista** راه‌اندازی کنند (`ARCHIVISTA_ENABLE_GRAPHQL=TRUE` و `ARCHIVISTA_ENABLE_SQL_STORE=TRUE`):

| عملیات | رابط HTTP / CLI | یادداشت‌ها |
|---|---|---|
| **بارگذاری خودکار هنگام تکمیل گام** | `witness run ... --enable-archivista --archivista-server https://archivista.internal` | نشانی پیش‌فرض بالادستی `https://archivista.testifysec.io` است؛ برای استقرارهای خصوصی بازنویسی کنید (`--archivista-headers "Authorization=Bearer ..."` در صورت احراز هویت) |
| **ذخیره دستی پاکت DSSE** | `archivistactl store <attestation.json>` یا `POST /v1/upload` | digestهای موضوع را در SQL نمایه‌سازی کرده و شیء DSSE خام را در S3/فایل‌سیستم ذخیره می‌کند و `gitoid` پاکت را برمی‌گرداند |
| **پرس‌وجوی گراف منشأ** | `POST /query` GraphQL: `{ subjects { edges { node { name subjectDigests { algorithm value } } } } }` | به `witness verify` امکان می‌دهد تمام گام‌های ساخت/ارزیابی بالادستی متصل به یک digest مدل را پیمایش کند |
| **دانلود / بسته آفلاین** | `archivistactl retrieve envelope <gitoid>` یا `GET /v1/download/{gitoid}` | از راستی‌آزمایی در رجیستری‌های ایزوله (air-gapped) یا بایگانی انطباق پشتیبانی می‌کند |
| **راستی‌آزمایی در پذیرش `CP 9`** | `witness verify --policy policy-signed.json --publickey pub.pem --artifactfile model.safetensors --enable-archivista --archivista-server ...` | با `conftest test --policy policies evidence-pack.json` برای دروازه‌های معنایی هوش مصنوعی ترکیب کنید |

---

## ۳. نگاشت سرتاسری دروازه‌های MLSecOps

1. **پیش از `witness run` (`CP 4` / `CP 5`):** مانیفست‌های دادگان، وزن‌های پایه مدل و پیکربندی‌ها توسط تصدیق‌گر `material` در Witness و وضعیت کد منبع توسط `git` هش می‌شوند.
2. **در حین `witness run --step cp7-cp9-gate` (`CP 7`):** پویش ایستا (`ai_security_scan.py`) و مجموعه‌های تیم قرمز به‌طور تمیز اجرا می‌شوند؛ `command-run` مقدار غیرقابل‌جعل `exitcode == 0` را ثبت می‌کند در حالی که `product` خروجی‌ها (از جمله JSON بسته شواهد) را هش می‌کند.
3. **در پذیرش `CP 8 ↔ CP 9`:**
   - بسته شواهد نهایی را به صورت DSSE بپیچید (`--emit-dsse` یا امضاشده از طریق Witness/Cosign) و در **Archivista** خصوصی ذخیره کنید.
   - **هر دو** دستور `witness verify` (اثبات یکپارچگی زنجیره رمزنگاری از git/materials تا چک‌پوینت و رد خروج غیرصفر) **و** `conftest test --policy policies` (اثبات `agentMisalignmentScore <= 0.15`، تطابق `boundToCp9Digest`، تثبیت طرح‌واره `MCP09` و ایزوله‌سازی خوشه `E.1.8`) را اجرا کنید.
