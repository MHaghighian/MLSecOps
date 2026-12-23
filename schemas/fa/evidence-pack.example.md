# نمونه‌های عینی بسته شواهد (Evidence Pack)

این نمونه‌های آماده بسته شواهد به‌طور مداوم با `check-jsonschema`، `scripts/verify_repo.py`، `conftest test` و `scripts/ai_security_scan.py` راستی‌آزمایی می‌شوند:

| نمونه | دامنه / قالب | کنترل‌های کلیدی نمایش‌داده‌شده |
|---|---|---|
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | `Agentic-MCP` (CycloneDX `1.6`) | `CP4`/`CP7` (`8` فاز تیم قرمز، `0.02` ناهنجاری هم‌راستایی)/تطابق `CP8↔CP9` روی `sha256:aaaa...`، هم‌ترازی هش مؤلفه `ML`، `tenantKvPartitioned: true`، `killSwitchEnabled`، `scopedCredentialsRequired`، `intentGateEnabled`، `memoryProvenanceVerified`، `delegationDepthMax: 2`، قفل‌کردن هش `SHA-256` برای `tools/list` در `payments-mcp` روی `HTTPS` و `rawPromptLoggingDisabled: true` |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | `Managed-API` (CycloneDX `1.7`) | پیوند `boundToCp9Digest` در `CP8` به `managedApiConfig.configSnapshotHash` (`sha256:cccc...`)، ثبت `dataProvenance` فصل ۴/۷ (`piiScanResult: "PASS"`، `vectorIndexVersionHash`، `backupRevocationVerified: true`)، `signatureMethod: "managed-config-snapshot"` و تله‌متری `SOC` |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | `Pretraining-Distributed` (`E.1.8`) | `conformanceProfile` سطح ۲ مبتنی بر `MLS-*`، توپولوژی کلاستر `FSDP`، `collectiveNetworkIsolated: true`، تأییدیه رمزنگاری‌شده (`Attestation`) نودهای کارگر، پیوند هش چک‌پوینت امضاشده، `preferenceDataProvenanceVerified` و `intermediateStageValidated: true` |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | `in-toto.io/Statement/v1` | پاکت تأییدیه رمزنگاری‌شده (`Attestation`) استاندارد `SLSA`/`in-toto v1` (سوژه `ResourceDescriptor` منطبق با هش) که بسته شواهد `Agentic-MCP` را زیر `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` بسته‌بندی می‌کند |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | `DSSE` (`application/vnd.in-toto+json`) | پاکت استاندارد `DSSE` کدگذاری‌شده با `Base64` سازگار با **Witness** (`in-toto/witness`)، **Cosign** و **Archivista** (`in-toto/archivista`) |

- تعریف اسکیما و قواعد: [evidence-pack.schema.md](evidence-pack.schema.md) · [README اسکیماها](README.md) · [راهنمای in-toto، Witness و Archivista](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md)
- خطاهای پذیرش (تست‌کیس‌های منفی برای `Conftest`): [`policies/testdata/`](../../policies/testdata/evidence-pack.fail-digest.json)

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies schemas/examples/evidence-pack.pretraining.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```
