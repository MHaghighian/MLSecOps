# سیاست پذیرش CP8 ↔ CP9 (`cp8_cp9_admission.rego`)

نمونه اجرایی Conftest/OPA (`package main` برای ارزیابی پیش‌فرض Conftest) که کنترل‌های انتشار و پذیرش فصل‌های ۴ تا ۱۶ را در Rego v1 پیاده‌سازی می‌کند.

- کد منبع: [`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) · آزمون‌های واحد: [`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego)
- موارد آزمون منفی: [`testdata/evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json) · [`testdata/evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)
- نمای کلی: [README سیاست‌ها](README.md) · همراه کوبرنتیز: [`policies/k8s/`](k8s-README.md)

## قواعد اعمال‌شده (بسته‌شدن در خطا / fail closed)

| کنترل / فصل | شرط مسدودشده (`deny`) |
|---|---|
| **فراداده / مالکیت** | نبود یا خالی‌بودن `metadata.systemScope` یا مالکان `sharedResponsibilityRecord` (`modelOwner`، `platformOwner`، `socOwner`) |
| **CP4 / داده و ACL مربوط به RAG** | `cp4_dataAndRagAclGate.status != "PASS"`، `dataProvenance.piiScanResult == "FAIL"`، وجود `vectorIndexVersionHash` با `backupRevocationVerified == false` یا `dataProvenance.metadataTagsImmutable == false` (`AISVS C8.1.2`) |
| **CP7 / اعتبارسنجی و هم‌ترازی** | `cp7_adversarialAndRedTeamGate.status != "PASS"`، `agentMisalignmentScore > 0.15`، `redTeamPhasesCompleted < 4` (برای `LLM-RAG`/`Agentic-MCP`)، `unreadableArtifactsDetected == true` یا `modelArtifact.quantizationReEvaluated == false` (`AISVS C3.2.2`) |
| **اتصال خلاصه رمزنگاری CP8 ↔ CP9** | `decision != "APPROVED"`، نبود یا بدشکل‌بودن `boundToCp9Digest` (`sha256:<64-hex>`)، عدم انطباق خلاصه رمزنگاری با `modelArtifact.sha256Digest` (غیرمدیریت‌شده) یا `managedApiConfig.configSnapshotHash` (`Managed-API`)، نبود `cp9_checkpointVerified` یا مقدار جایگزین موقت در `signatureMethod` (`none`، `n/a`، `na`، `null`، `tbd`) |
| **مؤلفه‌های CycloneDX (فصل ۵)** | `aisbom:unreadable == "true"` (بدون حساسیت به حروف بزرگ/کوچک)، درهم‌سازی‌های `MD5`/`SHA-1`، درهم‌سازی‌های بدشکل `SHA-256` مؤلفه، یا نبود `modelArtifact.sha256Digest` در فهرست SHA-256 مؤلفه‌های `machine-learning-model` (پشتیبانی از BOMهای چندمدلی) |
| **اجراگر محلی (`E.1.7`) و تله‌متری** | `localRunnerConfig.tcpHostExposed == true` بدون `networkIsolated == true` یا `runtimeTelemetry.rawPromptLoggingDisabled == false` |
| **امنیت و سایه‌افکنی MCP (`MCP09`)** | غیبت سرور در `mcpSchemaHashes`، پین‌های ۶۴-هگزی بدشکل یا `currentSchemaHash` بدشکل، انحراف درهم‌سازی طرح‌واره (`MCP` rug pull)، `serverName` تکراری یا متعارض در حروف بزرگ/کوچک و فاصله سفید، انتقال متن آشکار `http`/`ws` یا نقاط پایانی راه‌دور جعلی `http://`/`ws://` (به‌جز `localhost`/`127.0.0.1`/`[::1]`) و SSRF به فراداده ابر (`169.254.x.x`، `100.100.100.200`، `metadata.google.internal`، `metadata.azure.internal`، `fd00:ec2::254`، `::ffff:169.254.`، `0.0.0.0`) |
| **کنترل‌های عاملی (`ASI02`/`03`/`06`/`07`/`08`، `AISVS`) و KV** | نبود `killSwitchEnabled`، `scopedCredentialsRequired` یا `intentGateEnabled` در `Agentic-MCP`؛ حافظه ماندگار بدون `memoryProvenanceVerified`؛ `delegationDepthMax > 4`؛ `samplingEnabled` بدون `samplingBudgetCapped`؛ `crossModelKvCacheReuse` بدون کنترل هم‌ترازی / تفکیک KV مستأجر؛ مقدار صریح `false` برای `pdpTimeoutFailClosed` (`C9.5.8`)، `skillsPinned` (`C9.3.10`–`14`)، `mcpLaunchConfigBound` (`C10.4.22`) یا `mcpElicitationNoSecrets` (`C10.4.18`)؛ یا سطح `3` در `Agentic-MCP` بدون `pdpTimeoutFailClosed == true` و `skillsPinned == true` |
| **پیش‌آموزش توزیع‌شده / RLHF (`E.1.8`)** | در `Pretraining-Distributed`: نبود `trainingClusterConfig`، شبکه جمعی ایزوله‌نشده (`collectiveNetworkIsolated != true`)، گره‌های کارگر تصدیق‌نشده (`workerAttestationVerified != true`)، چک‌پوینت‌های امضانشده (`checkpointSignedAndDigestBound != true`)، اصالت تاییدنشده داده‌های ترجیح (`preferenceDataProvenanceVerified != true`)، نبود دروازه SFT-to-DPO (`intermediateStageValidated == false`) یا `rewardModelHackingChecked == false` (`C3.5.2`) |
| **پروفایل انطباق (`MLS-*`)** | اعلام `conformanceProfile.targetLevel >= 2` بدون حداقل یک شناسه کنترل `MLS-*` در `conformanceProfile.controlIds` |

## اجرای محلی

```bash
conftest verify --policy policies
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
```

ببینید: [فصل ۶ — اتصال CP 8 به CP 9](../../chapters-fa/06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou) و [فصل ۸ — امنیت هوش مصنوعی عاملی](../../chapters-fa/08-agentic-ai-security.md).
