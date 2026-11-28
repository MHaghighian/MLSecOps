# طرح‌واره‌های ماشین‌خوان بسته شواهد (Evidence Pack)

این پوشه الگوی **بسته شواهد (Evidence Pack)** فصل ۱۱ را به JSON قابل اعتبارسنجی (Draft 2020-12) تبدیل می‌کند.

| فایل | هدف |
|---|---|
| [`evidence-pack.schema.json`](../evidence-pack.schema.json) | طرح‌واره JSON Schema (Draft 2020-12) برای بسته شواهد انتشار، هم‌راستا با *تم‌های* CycloneDX 1.6/1.7، نقاط کنترل چرخه عمر (`CP 4 / 7 / 8 / 9`)، محدودیت‌های شرطی `allOf` برای هر دامنه (از جمله `Pretraining-Distributed`)، `dataProvenance`، `localRunnerConfig`، `trainingClusterConfig`، `conformanceProfile` (`MLS-*`)، `runtimeAgentConfig` و `runtimeTelemetry` |
| [`mlsecops-attestation.v1.schema.json`](../mlsecops-attestation.v1.schema.json) | پاکت تصدیق استاندارد `https://in-toto.io/Statement/v1` (موضوع `ResourceDescriptor` منطبق‌شده با خلاصه رمزنگاری/digest) که JSON بسته شواهد را تحت `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` بسته‌بندی می‌کند |
| [`dsse-envelope.v1.schema.json`](../dsse-envelope.v1.schema.json) | پاکت استاندارد **DSSE** (`payloadType: "application/vnd.in-toto+json"`) سازگار با Cosign، **Witness** و **Archivista** |
| [`evidence-pack.schema.md`](evidence-pack.schema.md) | مرجع کامل قرارداد فیلد به فیلد و رفتار اعتبارسنجی |
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | نمونه تکمیل‌شده `Agentic-MCP` (CycloneDX 1.6، `mcpSchemaHashes` پین‌شده، تفکیک KV، تله‌متری SOC) |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | نمونه تکمیل‌شده `Managed-API` (CycloneDX 1.7، `configSnapshotHash`، `dataProvenance` برای RAG، ابطال نسخه پشتیبان) |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | نمونه تکمیل‌شده `Pretraining-Distributed` (`FSDP`، شبکه جمعی ایزوله‌شده، تصدیق گره کارگر، اتصال خلاصه رمزنگاری چک‌پوینت، `conformanceProfile` با `MLS-*`) |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | تصدیق تکمیل‌شده `in-toto.io/Statement/v1` که بسته شواهد `Agentic-MCP` را در بر می‌گیرد |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | پاکت تکمیل‌شده **DSSE** حامل `in-toto Statement v1` کدگذاری‌شده با Base64 برای گردش‌کارهای Witness / Archivista |

## نحوه استفاده

1. به ازای هر انتشار یا چرخه CT یک فایل JSON بسته شواهد صادر کنید (رجیستری، مصنوع CI یا خروجی GRC).
2. اعتبارسنجی ساختاری را در برابر Draft 2020-12 به‌همراه زمان-تاریخ سخت‌گیرانه RFC-3339 انجام دهید:

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.example.json
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.managed-api.example.json
```

3. قواعد پذیرش معنایی (`CP4` / `CP7` / `CP8↔CP9` / `MCP09`) را با Conftest / OPA اعمال کنید:

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
```

4. درهم‌سازی‌های پین‌شده ابزارهای MCP را بررسی کنید و از طریق اسکنر بدون وابستگی ([scripts/README.fa.md](../../scripts/README.fa.md)) برای تزریق/SSRF/رشته‌های اسرار اسکن انجام دهید:

```bash
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json --fail-on HIGH
```

همچنین ببینید: [فصل ۱۱ — بسته شواهد ماشین‌خوان](../../chapters-fa/11-governance-evidence.md#بسته-شواهد-قابلخواندن-برای-ماشین)، [پیوست E.4](../../chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template)، [`policies/`](../../policies/fa/README.md).

این طرح‌واره **راهنمای پیاده‌سازی جامعه‌محور** است و یک قالب فایل الزامی ISO/OWASP نیست. سازمان‌ها می‌توانند فیلدهای اختیاری را گسترش دهند (`additionalProperties: true`)؛ محیط‌های عملیاتی سطح ۲ به بالا باید `lifecycleControlGates` (`CP 4/7/8`)، اتصال خلاصه رمزنگاری متناسب با دامنه (`modelArtifact` یا `managedApiConfig`) و `cryptographicProvenance` (`CP 9`) را حفظ کنند.
