# طرح‌واره‌های ماشین‌خوان بسته شواهد (Evidence Pack)

این پوشه الگوی **بسته شواهد (`Evidence Pack`)** فصل ۱۱ را به اسکیمای `JSON` قابل اعتبارسنجی (`Draft 2020-12`) تبدیل می‌کند.

| فایل | هدف |
|---|---|
| [`evidence-pack.schema.json`](../evidence-pack.schema.json) | اسکیمای `JSON` (`Draft 2020-12`) برای بسته شواهد انتشار؛ هم‌راستا با *تم‌های* `CycloneDX 1.6/1.7`، گیت‌های چرخه عمر (`CP 4 / 7 / 8 / 9`)، شرط‌های `allOf` مخصوص هر دامنه (شامل `Pretraining-Distributed`)، `dataProvenance`، `localRunnerConfig`، `trainingClusterConfig`، `conformanceProfile` (`MLS-*`)، `runtimeAgentConfig` و `runtimeTelemetry` |
| [`mlsecops-attestation.v1.schema.json`](../mlsecops-attestation.v1.schema.json) | پاکت تأییدیه رمزنگاری‌شده (`Attestation`) استاندارد `https://in-toto.io/Statement/v1` (سوژه `ResourceDescriptor` منطبق با هش) که `JSON` بسته شواهد را زیر `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` بسته‌بندی می‌کند |
| [`dsse-envelope.v1.schema.json`](../dsse-envelope.v1.schema.json) | پاکت استاندارد **DSSE** (`payloadType: "application/vnd.in-toto+json"`) سازگار با `Cosign`، **Witness** و **Archivista** |
| [`evidence-pack.schema.md`](evidence-pack.schema.md) | مرجع کامل قرارداد فیلدبه‌فیلد و قواعد اعتبارسنجی |
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | نمونه تکمیل‌شده `Agentic-MCP` (`CycloneDX 1.6`، هش‌های قفل‌شده `mcpSchemaHashes`، جداسازی کش `KV`، تله‌متری `SOC`) |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | نمونه تکمیل‌شده `Managed-API` (`CycloneDX 1.7`، `configSnapshotHash`، `dataProvenance` برای `RAG`، ابطال نسخه پشتیبان) |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | نمونه تکمیل‌شده `Pretraining-Distributed` (`FSDP`، شبکه جمعی ایزوله‌شده، تأییدیه رمزنگاری‌شده نود کارگر، پیوند هش چک‌پوینت، `conformanceProfile` با `MLS-*`) |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | تأییدیه رمزنگاری‌شده تکمیل‌شده `in-toto.io/Statement/v1` حاوی بسته شواهد `Agentic-MCP` |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | پاکت تکمیل‌شده **DSSE** حاوی `in-toto Statement v1` کدگذاری‌شده با `Base64` برای گردش کار `Witness` و `Archivista` |

## نحوه استفاده

1. به ازای هر انتشار یا چرخه `CT` یک فایل `JSON` بسته شواهد بسازید (در رجیستری، خروجی `CI` یا سیستم `GRC`).
2. اعتبارسنجی ساختاری را روی `Draft 2020-12` همراه با بررسی دقیق `RFC-3339` اجرا کنید:

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.example.json
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.managed-api.example.json
```

3. قواعد پذیرش معنایی (`CP4` / `CP7` / `CP8↔CP9` / `MCP09`) را با `Conftest` / `OPA` اعمال کنید:

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
```

4. هش‌های قفل‌شده ابزارهای `MCP` را بررسی کنید و فایل‌ها را برای تزریق، `SSRF` یا اسرار (`Secrets`) با اسکنر بدون وابستگی ([scripts/README.fa.md](../../scripts/README.fa.md)) اسکن کنید:

```bash
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json --fail-on HIGH
```

همچنین ببینید: [فصل ۱۱ — بسته شواهد ماشین‌خوان](../../chapters-fa/11-governance-evidence.md#بسته-شواهد-قابلخواندن-برای-ماشین)، [پیوست E.4](../../chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template)، [`policies/`](../../policies/fa/README.md).

این اسکیما **راهنمای پیاده‌سازی جامعه‌محور** است و قالب اجباری `ISO`/`OWASP` نیست. سازمان‌ها می‌توانند فیلدهای دلخواه خود را اضافه کنند (`additionalProperties: true`)، اما استقرارهای سطح ۲ به بالا در محیط تولید (`Production`) باید `lifecycleControlGates` (`CP 4/7/8`)، پیوند هش متناسب با دامنه (`modelArtifact` یا `managedApiConfig`) و `cryptographicProvenance` (`CP 9`) را حفظ کنند.
