# سیاست پذیرش CP8 ↔ CP9 (`cp8_cp9_admission.rego`)

نمونه اجرایی `Conftest`/`OPA` (`package main` برای ارزیابی پیش‌فرض `Conftest`) که کنترل‌های انتشار و پذیرش فصل‌های ۴ تا ۱۶ را در `Rego v1` پیاده‌سازی می‌کند.

- کد منبع: [`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) · تست‌های واحد: [`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego)
- تست‌کیس‌های منفی: [`testdata/evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json) · [`testdata/evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)
- نمای کلی: [README سیاست‌ها](README.md) · سیاست همراه کوبرنتیز: [`policies/k8s/`](k8s-README.md)

## قواعد اعمال‌شده (بسته‌شدن در خطا / fail closed)

| کنترل / فصل | شرط مسدودشدن (`deny`) |
|---|---|
| **فراداده / مالکیت** | نبود یا خالی‌بودن `metadata.systemScope` یا مالکان `sharedResponsibilityRecord` (`modelOwner`، `platformOwner`، `socOwner`) |
| **CP4 / داده و ACL مربوط به RAG** | `cp4_dataAndRagAclGate.status != "PASS"`، `dataProvenance.piiScanResult == "FAIL"`، وجود `vectorIndexVersionHash` همراه با `backupRevocationVerified == false` یا `dataProvenance.metadataTagsImmutable == false` (`AISVS C8.1.2`) |
| **CP7 / اعتبارسنجی و هم‌راستایی** | `cp7_adversarialAndRedTeamGate.status != "PASS"`، `agentMisalignmentScore > 0.15`، `redTeamPhasesCompleted < 4` (برای `LLM-RAG`/`Agentic-MCP`)، `unreadableArtifactsDetected == true` یا `modelArtifact.quantizationReEvaluated == false` (`AISVS C3.2.2`) |
| **پیوند هش CP8 ↔ CP9** | `decision != "APPROVED"`، نبود یا نامعتبر بودن `boundToCp9Digest` (`sha256:<64-hex>`)، ناهماهنگی هش با `modelArtifact.sha256Digest` (مدل غیرمدیریت‌شده) یا `managedApiConfig.configSnapshotHash` (`Managed-API`)، نبود `cp9_checkpointVerified` یا مقدار موقت (`Placeholder`) در `signatureMethod` (`none`، `n/a`، `na`، `null`، `tbd`) |
| **مؤلفه‌های CycloneDX (فصل ۵)** | مقدار `aisbom:unreadable == "true"` (بدون حساسیت به بزرگی و کوچکی حروف)، هش‌های ضعیف `MD5`/`SHA-1`، هش‌های `SHA-256` نامعتبر، یا نبود `modelArtifact.sha256Digest` در فهرست هش‌های `SHA-256` مؤلفه‌های `machine-learning-model` (با پشتیبانی از `BOM`های چندمدلی) |
| **رانر محلی (`E.1.7`) و تله‌متری** | `localRunnerConfig.tcpHostExposed == true` بدون `networkIsolated == true` یا `runtimeTelemetry.rawPromptLoggingDisabled == false` |
| **امنیت و MCP سایه (`MCP09`)** | ثبت‌نشدن سرور در `mcpSchemaHashes`، نامعتبر بودن هش‌های قفل‌شده ۶۴-هگزی یا `currentSchemaHash`، تغییر اسکیما (`Rug Pull` در `MCP`)، `serverName` تکراری یا متعارض با تفاوت حروف بزرگ/کوچک و فاصله اضافه، ارتباط بدون رمزنگاری `http`/`ws` یا آدرس‌های از راه دور جعلی `http://`/`ws://` (به‌جز `localhost`/`127.0.0.1`/`[::1]`) و `SSRF` به سرویس متادیتای ابر (`169.254.x.x`، `100.100.100.200`، `metadata.google.internal`، `metadata.azure.internal`، `fd00:ec2::254`، `::ffff:169.254.`، `0.0.0.0`) |
| **کنترل‌های ایجنتی (`ASI02`/`03`/`06`/`07`/`08`، `AISVS`) و KV** | نبود `killSwitchEnabled`، `scopedCredentialsRequired` یا `intentGateEnabled` در `Agentic-MCP`؛ حافظه ماندگار بدون `memoryProvenanceVerified`؛ `delegationDepthMax > 4`؛ `samplingEnabled` بدون `samplingBudgetCapped`؛ `crossModelKvCacheReuse` بدون کنترل هم‌راستایی و جداسازی کش `KV` بین تیم‌ها؛ مقدار صریح `false` برای `pdpTimeoutFailClosed` (`C9.5.8`)، `skillsPinned` (`C9.3.10`–`14`)، `mcpLaunchConfigBound` (`C10.4.22`) یا `mcpElicitationNoSecrets` (`C10.4.18`)؛ یا سطح `3` در `Agentic-MCP` بدون `pdpTimeoutFailClosed == true` و `skillsPinned == true` |
| **پیش‌آموزش توزیع‌شده / RLHF (`E.1.8`)** | در `Pretraining-Distributed`: نبود `trainingClusterConfig`، ایزوله‌نبودن شبکه جمعی (`collectiveNetworkIsolated != true`)، نودهای کارگر بدون تأییدیه رمزنگاری‌شده (`workerAttestationVerified != true`)، چک‌پوینت‌های امضانشده (`checkpointSignedAndDigestBound != true`)، احرازنشدن منشأ داده‌های ترجیح (`preferenceDataProvenanceVerified != true`)، نبود گیت `SFT-to-DPO` (`intermediateStageValidated == false`) یا `rewardModelHackingChecked == false` (`C3.5.2`) |
| **پروفایل انطباق (`MLS-*`)** | اعلام `conformanceProfile.targetLevel >= 2` بدون حداقل یک شناسه کنترل `MLS-*` در `conformanceProfile.controlIds` |

## اجرای محلی

```bash
conftest verify --policy policies
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
```

ببینید: [فصل ۶ — اتصال CP 8 به CP 9](../../chapters-fa/06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou) و [فصل ۸ — امنیت سیستم‌های ایجنتی](../../chapters-fa/08-agentic-ai-security.md).
