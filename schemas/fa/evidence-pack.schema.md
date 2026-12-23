# طرح‌واره JSON بسته شواهد (Evidence Pack)

اسکیمای `JSON` قابل پردازش ماشینی ([Draft 2020-12](../evidence-pack.schema.json)) هم‌راستا با تم‌های `CycloneDX 1.6/1.7` و گیت‌های کنترلی `MLSecOps` (**4 / 7 / 8 / 9**).

- فایل‌های اسکیما: [`evidence-pack.schema.json`](../evidence-pack.schema.json) · [`mlsecops-attestation.v1.schema.json`](../mlsecops-attestation.v1.schema.json) (بیانیه `in-toto` v1) · [`dsse-envelope.v1.schema.json`](../dsse-envelope.v1.schema.json) (پاکت `DSSE`)
- نمونه‌های تکمیل‌شده: [راهنمای نمونه‌ها](evidence-pack.example.md) (`Agentic-MCP` + `Managed-API` + `Pretraining-Distributed` + `in-toto` v1 + `DSSE`)
- راهنماهای انطباق و اصالت: [هم‌راستایی استانداردها و پروفایل `MLS-*`](../../references/fa/STANDARDS-ALIGNMENT.md) · [in-toto، Witness و Archivista](../../references/fa/INTOTO-WITNESS-ARCHIVISTA.md)
- نمای کلی: [README اسکیماها](README.md) · سیاست پذیرش: [`policies/cp8_cp9_admission`](../../policies/fa/cp8_cp9_admission.md)

## ساختار سطح بالا و قرارداد فیلدها

| شیء / فیلد | الزامی | محدودیت‌های کلیدی |
|---|---|---|
| `bomFormat` / `specVersion` / `version` | بله | `"CycloneDX"`، `"1.6"` یا `"1.7"`، عدد صحیح `>= 1` |
| `metadata` | بله | مقدار `timestamp` با قالب سخت‌گیرانه `RFC-3339` (`date-time` + `pattern`)، مقادیر مجاز `systemScope` (`Classical-ML`، `LLM-RAG`، `Agentic-MCP`، `Multimodal-Edge`، `Managed-API`، `Pretraining-Distributed`)، `sharedResponsibilityRecord` (`modelOwner`، `platformOwner`، `socOwner`) |
| `lifecycleControlGates` | بله | `cp4_dataAndRagAclGate.status` (`PASS`/`BLOCK`)، `cp7_adversarialAndRedTeamGate` (`status`، `unreadableArtifactsDetected`، `redTeamPhasesCompleted` `0..8`، `agentMisalignmentScore` `0..1`)، `cp8_releaseDecisionGate` (`decision`: `APPROVED`/`REJECTED`، `approverRole`، `boundToCp9Digest`: `sha256:<64-hex>`) |
| `cryptographicProvenance` | بله | `cp9_checkpointVerified` (`boolean`)، `signatureMethod` (`minLength: 1`)، فیلدهای اختیاری `teeAttestationProvider` و `mcpSchemaHashes` (`serverName -> 64-hex SHA-256`) |
| `conformanceProfile` | اختیاری | `profileVersion`، `targetLevel` (`1` / `2` / `3`)، آرایه `controlIds[]` منطبق با `^MLS-(?:CP\|SC\|DT\|AG\|RT\|TR)-[0-9]{2}$` |
| `components` | اختیاری | آرایه `BOM` (`name`، `type`، `hashes[]`، `properties[]` مانند `aisbom:unreadable`) |
| `modelArtifact` | شرطی | الزامی، مگر وقتی `systemScope == "Managed-API"`؛ `sha256Digest` (`sha256:<64-hex>`)، فیلد اختیاری `quantizationReEvaluated` (`AISVS C3.2.2`) |
| `managedApiConfig` | شرطی | الزامی وقتی `systemScope == "Managed-API"`؛ `configSnapshotHash` (`sha256:<64-hex>`)، `provider`، `deploymentId`، `region`، `apiVersion` |
| `dataProvenance` | اختیاری | `datasetVersion`، `lineageUri`، `piiScanResult` (`PASS`/`FAIL`)، `vectorIndexVersionHash`، `backupRevocationVerified`، `metadataTagsImmutable` (`C8.1.2`)، `embeddingAnomalyQuarantineActive` (`C8.2.2`) |
| `localRunnerConfig` | اختیاری | فیلدهای پیوست `E.1.7` (`modelOciDigest`، `modelRegistry`، `engineVersion`، `tcpHostExposed`، `networkIsolated`) |
| `trainingClusterConfig` | شرطی | الزامی وقتی `systemScope == "Pretraining-Distributed"` (`E.1.8`)؛ `topology` (`DDP`/`FSDP`/`Zero-3`/`RLHF-PPO`/`DPO`/`Hybrid`)، `collectiveNetworkIsolated`، `workerAttestationVerified`، `checkpointSignedAndDigestBound`، `preferenceDataProvenanceVerified`، `gradientClippingActive`، `intermediateStageValidated`، `dpTrainingApplied`، `rewardModelHackingChecked` (`C3.5.2`) |
| `inferenceConfig` | اختیاری | `crossModelKvCacheReuse`، `kvAlignmentControlActive`، `tenantKvPartitioned`، `samplingParamsBounded` (`C11.3.5`) |
| `runtimeAgentConfig` | شرطی | الزامی وقتی `systemScope == "Agentic-MCP"` است (نیازمند `killSwitchEnabled`، `scopedCredentialsRequired`)؛ شامل فیلدهای `intentGateEnabled`، `pdpTimeoutFailClosed` (`C9.5.8`)، `skillsPinned` (`C9.3.10`–`14`)، `memoryStoreEnabled`، `memoryProvenanceVerified`، `delegationDepthMax` (`0..10`)، `samplingEnabled`، `samplingBudgetCapped`، `mcpLaunchConfigBound` (`C10.4.22`)، `mcpElicitationNoSecrets` (`C10.4.18`)، `senderConstrainedTokensRequired` (`C10.3.5`) و `mcpTools[]` (`serverName`، `transport`، `endpoint`، `currentSchemaHash`) |
| `runtimeTelemetry` | اختیاری | `siemFeedActive`، `rawPromptLoggingDisabled` |

## محدودیت‌های شرطی `allOf` و تضمین‌های QA منفی

1. **دامنه `Managed-API`:** نیازمند `managedApiConfig.configSnapshotHash` است؛ `modelArtifact` لازم نیست.
2. **تمام دامنه‌های غیرمدیریت‌شده (`Classical-ML`، `LLM-RAG`، `Agentic-MCP`، `Multimodal-Edge`، `Pretraining-Distributed`):** نیازمند `modelArtifact.sha256Digest` هستند.
3. **دامنه `Agentic-MCP`:** نیازمند `runtimeAgentConfig` همراه با `killSwitchEnabled` و `scopedCredentialsRequired` است.
4. **دامنه `Pretraining-Distributed`:** نیازمند `trainingClusterConfig` (`topology`، `collectiveNetworkIsolated`، `workerAttestationVerified`، `checkpointSignedAndDigestBound`، `preferenceDataProvenanceVerified`) است.
5. **پاکت `in-toto` v1 (`mlsecops-attestation.v1.schema.json`):** `_type == "https://in-toto.io/Statement/v1"` و `predicate` را با `referencing.Registry` محلی در برابر `evidence-pack.schema.json` اعتبارسنجی می‌کند.
6. **اعتبارسنجی سخت‌گیرانه تاریخ و ساعت:** `scripts/verify_repo.py` هم خطاهای الگو و هم تاریخ‌های تقویمی نامعتبر (مثل `2026-99-99T00:00:00Z`) را از طریق `@checker.checks("date-time", raises=ValueError)` بررسی می‌کند.

## اعتبارسنجی

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/evidence-pack.schema.json path/to/evidence-pack.json
python scripts/verify_repo.py
```

ببینید: [فصل ۱۱ — بسته شواهد ماشین‌خوان](../../chapters-fa/11-governance-evidence.md#بسته-شواهد-قابلخواندن-برای-ماشین) و [پیوست E.4](../../chapters-fa/17-appendix-e-implementation-reference.md#e4-الگوی-بسته-شواهد-evidence-pack-template).
