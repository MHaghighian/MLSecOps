# نمونه‌های سیاست Witness و Archivista (`policies/witness/`)

قالب سیاست اجرایی **Witness** (`in-toto/witness`) و گردش‌کاری که **تأییدیه‌های رمزنگاری‌شده (`Attestations`) `in-toto`**، **پاکت‌های `DSSE`**، **مجموعه‌گام‌های `Witness` (`https://witness.dev/attestations/collection/v0.1`)** و **مخزن گراف منشأ `Archivista`** را به گیت‌های `CP 7 / CP 8 ↔ CP 9` در `MLSecOps` وصل می‌کند.

- فایل قالب: [`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json)
- مرجع تفصیلی معماری و پروتکل: [`references/INTOTO-WITNESS-ARCHIVISTA.md`](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md)
- اسکیماهای همراه: [`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json)

---

## ۱. آنچه [`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json) راستی‌آزمایی می‌کند

در **Witness**، سیاست هر گام مشخص می‌کند که کدام شناسه‌های URI تأییدگرها باید درون پاکت امضاشده `https://witness.dev/attestations/collection/v0.1` حضور داشته باشند. ماژول‌های `OPA Rego` **کدگذاری‌شده با `Base64`** (`regopolicies[].module`) هم درون همین سیاست قرار می‌گیرند و هرگاه `deny[msg]` برقرار شود، به‌صورت `fail-closed` اجرا را متوقف می‌کنند:

| نوع تأییدگر | بررسی اعمال‌شده | دلیل فنی |
|---|---|---|
| `https://witness.dev/attestations/git/v0.1` | مقدار غیرخالی `input.status` (مخزن `git` دارای تغییرات ثبت‌نشده) را رد می‌کند | جلوگیری از ورود پچ‌های محلی ردیابی‌نشده به چک‌پوینت‌های منتشرشده |
| `https://witness.dev/attestations/material/v0.1` | هش `SHA-256` فایل‌های ورودی پیش از اجرای گام را ثبت می‌کند | پیوند زدن دیتاست‌ها و فایل‌های پیکربندی ورودی به گراف منشأ |
| `https://witness.dev/attestations/product/v0.1` | هش `SHA-256` فایل‌های خروجی پس از اجرای گام را ثبت می‌کند | پیوند زدن وزن‌های مدل و فایل بسته شواهد خروجی به زنجیره |
| `https://witness.dev/attestations/command-run/v0.1` | مقدار `input.exitcode != 0` را رد می‌کند (`package commandrun`) | اثبات اینکه دستور ارزیابی `CP 7` و بسته‌بندی `CP 9` بدون خطا و دورزدن اجرا شده است |

> **چرا `Rego` درون `JSON` با `Base64` کدگذاری می‌شود و جدا از `policies/*.rego` می‌ماند؟** فایل سیاست `Witness` فیلد `regopolicies[].module` را در قالب `Base64` ذخیره می‌کند و قواعد را با سینتکس `deny[msg] { ... }` (`package commandrun` / `package git`) اجرا می‌کند، در حالی که `Conftest` (`v0.71+` / `OPA v1`) فایل `policies/cp8_cp9_admission.rego` را ارزیابی می‌کند. جدا نگه‌داشتن این قالب در `policies/witness/` مانع تداخل سینتکس با `Conftest` می‌شود و هم‌زمان به `scripts/verify_repo.py` و `tests/test_ai_security_scan.py` اجازه می‌دهد هر ماژول داخل فایل را به‌طور خودکار دیکد و اعتبارسنجی کنند.

---

## ۲. دستورات CI / CD و پذیرش

پیش از راستی‌آزمایی با `witness verify`، فایل `mlsecops-witness-policy.json` را با کلید مرجع انتشار خود امضا کنید (`REPLACE-WITH-KEY-SHA256` را با شناسه کلید عمومی / `PEM` جایگزین کنید) و پاکت‌های `DSSE` نمونه را با خروجی واقعی عوض کنید:

```bash
# 1. Wrap CP7 / Evidence Pack generation inside Witness + push DSSE collection to private Archivista
witness run \
  --step cp7-cp9-gate \
  --attestations git,material,product,command-run \
  --signer-file-key-path signer.pem \
  --enable-archivista \
  --archivista-server https://archivista.internal.example \
  -o cp7-cp9.witness.json \
  -- python scripts/ai_security_scan.py --mcp configs/mcp.json --model dist/model.safetensors --fail-on HIGH

# 2. Wrap the release Evidence Pack in an in-toto Statement v1 or DSSE envelope (ready for Cosign / Archivista)
python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json > evidence-pack.intoto.json
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json > evidence-pack.dsse.json

# 3. Verify artifact & provenance graph at CP9 admission using signed policy + Archivista
witness verify \
  --policy policy-signed.json \
  --publickey policy-pub.pem \
  --artifactfile dist/model.safetensors \
  --enable-archivista \
  --archivista-server https://archivista.internal.example
```

بهتر است همیشه `witness verify` (اثبات اصالت گام‌ها و زنجیره `materials`/`products`) را در کنار `conftest test --policy policies evidence-pack.json` (قواعد پذیرش اختصاصی هوش مصنوعی برای `CP4`/`CP7`/`CP8↔CP9`/`MCP09`/`E.1.8`) اجرا کنید.
