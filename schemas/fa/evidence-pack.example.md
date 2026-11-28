# نمونه‌های عینی بسته شواهد (Evidence Pack)

نمونه‌های تکمیل‌شده بسته شواهد که به‌طور پیوسته توسط `check-jsonschema`، `scripts/verify_repo.py`، `conftest test` و `scripts/ai_security_scan.py` راستی‌آزمایی می‌شوند:

| نمونه | دامنه / قالب | کنترل‌های کلیدی نمایش‌داده‌شده |
|---|---|---|
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | `Agentic-MCP` (CycloneDX `1.6`) | `CP4`/`CP7` (`8` فاز تیم قرمز، `0.02` ناهم‌ترازی)/انطباق `CP8↔CP9` بر `sha256:aaaa...`، هم‌ترازی درهم‌سازی مؤلفه `ML`، `tenantKvPartitioned: true`، `killSwitchEnabled`، `scopedCredentialsRequired`، `intentGateEnabled`، `memoryProvenanceVerified`، `delegationDepthMax: 2`، SHA-256 پین‌شده `tools/list` برای `payments-mcp` بر بستر HTTPS و `rawPromptLoggingDisabled: true` |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | `Managed-API` (CycloneDX `1.7`) | `boundToCp9Digest` در `CP8` را به `managedApiConfig.configSnapshotHash` (`sha256:cccc...`) متصل می‌کند، شامل `dataProvenance` فصل ۴/فصل ۷ (`piiScanResult: "PASS"`، `vectorIndexVersionHash`، `backupRevocationVerified: true`)، `signatureMethod: "managed-config-snapshot"` و تله‌متری SOC است |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | `Pretraining-Distributed` (`E.1.8`) | `conformanceProfile` سطح ۲ مبتنی بر `MLS-*`، توپولوژی خوشه `FSDP`، `collectiveNetworkIsolated: true`، تصدیق گره کارگر، اتصال خلاصه رمزنگاری چک‌پوینت امضاشده، `preferenceDataProvenanceVerified` و `intermediateStageValidated: true` |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | `in-toto.io/Statement/v1` | پاکت تصدیق استاندارد SLSA/`in-toto` v1 (موضوع `ResourceDescriptor` منطبق‌شده با خلاصه رمزنگاری) که بسته شواهد `Agentic-MCP` را تحت `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` بسته‌بندی می‌کند |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | `DSSE` (`application/vnd.in-toto+json`) | پاکت استاندارد DSSE کدگذاری‌شده با Base64 سازگار با **Witness** (`in-toto/witness`)، **Cosign** و **Archivista** (`in-toto/archivista`) |

- تعریف طرح‌واره و قواعد: [evidence-pack.schema.md](evidence-pack.schema.md) · [README طرح‌واره‌ها](README.md) · [راهنمای in-toto، Witness و Archivista](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md)
- خطاهای پذیرش (موارد آزمون منفی برای Conftest): [`policies/testdata/`](../../policies/testdata/evidence-pack.fail-digest.json)

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies schemas/examples/evidence-pack.pretraining.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```
