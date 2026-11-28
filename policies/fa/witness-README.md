# نمونه‌های سیاست Witness و Archivista (`policies/witness/`)

قالب سیاست اجرایی **Witness** (`in-toto/witness`) و گردش‌کار متصل‌کننده **تصدیق‌های in-toto (Attestations)**، **پاکت‌های DSSE**، **مجموعه‌گام‌های Witness (`https://witness.dev/attestations/collection/v0.1`)** و **ذخیره‌سازی گراف اصالت Archivista** در کنار دروازه‌های `CP 7 / CP 8 ↔ CP 9` در MLSecOps.

- فایل قالب: [`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json)
- مرجع تفصیلی معماری و پروتکل: [`references/INTOTO-WITNESS-ARCHIVISTA.md`](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md)
- طرح‌واره‌های همراه: [`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json)

---

## ۱. آنچه [`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json) راستی‌آزمایی می‌کند

در **Witness**، سیاست‌های گام، URIهای تصدیق‌گر الزامی را درون یک پاکت امضاشده `https://witness.dev/attestations/collection/v0.1` به‌همراه ماژول‌های OPA Rego تعبیه‌شده و **کدگذاری‌شده با Base64** (`regopolicies[].module`) تعریف می‌کنند که هنگام تطابق `deny[msg]` به‌صورت fail-closed مسدود می‌شوند:

| نوع تصدیق‌گر | بررسی اعمال‌شده | دلیل منطقی |
|---|---|---|
| `https://witness.dev/attestations/git/v0.1` | مقدار غیرخالی `input.status` (فضای کاری کثیف git) را رد می‌کند | جلوگیری از نفوذ وصله‌های محلی ردیابی‌نشده به چک‌پوینت‌های منتشرشده |
| `https://witness.dev/attestations/material/v0.1` | خلاصه رمزنگاری SHA-256 فایل‌های ورودی پیش از گام را ثبت می‌کند | اتصال ورودی‌های مجموعه داده/پیکربندی به گراف اصالت |
| `https://witness.dev/attestations/product/v0.1` | خلاصه رمزنگاری SHA-256 فایل‌های خروجی پس از گام را ثبت می‌کند | اتصال وزن‌های مدل و خروجی‌های بسته شواهد |
| `https://witness.dev/attestations/command-run/v0.1` | `input.exitcode != 0` را رد می‌کند (`package commandrun`) | اثبات اینکه دستور ارزیابی `CP 7` / بسته‌بندی `CP 9` بدون دورزدن با موفقیت اجرا شده است |

> **چرا Rego درون JSON با Base64 کدگذاری شده (و جدا از `policies/*.rego` نگه داشته می‌شود):** JSON سیاست Witness مقدار `regopolicies[].module` را به‌صورت Base64 ذخیره می‌کند و ماژول‌های Rego نوشته‌شده با `deny[msg] { ... }` (`package commandrun` / `package git`) را ارزیابی می‌کند، در حالی که Conftest (`v0.71+` / OPA `v1`) فایل `policies/cp8_cp9_admission.rego` را ارزیابی می‌کند. نگه‌داشتن این قالب در `policies/witness/` از تداخل گویش Conftest جلوگیری کرده و در عین حال به `scripts/verify_repo.py` و `tests/test_ai_security_scan.py` اجازه می‌دهد هر ماژول تعبیه‌شده را به‌طور خودکار رمزگشایی و اعتبارسنجی کنند.

---

## ۲. دستورات CI / CD و پذیرش

پیش از راستی‌آزمایی با `witness verify`، فایل `mlsecops-witness-policy.json` را با کلید مرجع انتشار خود امضا کنید (`REPLACE-WITH-KEY-SHA256` را با شناسه کلید عمومی / PEM پر کنید) و پاکت‌های DSSE نمونه را جایگزین نمایید:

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

`witness verify` (اصالت گام + زنجیره materials/products) را با `conftest test --policy policies evidence-pack.json` (قواعد پذیرش ویژه هوش مصنوعی `CP4`/`CP7`/`CP8↔CP9`/`MCP09`/`E.1.8`) جفت کنید.
