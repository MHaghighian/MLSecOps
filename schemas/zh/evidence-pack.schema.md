# 证据包 JSON Schema

机器可读的 JSON Schema（[Draft 2020-12](../evidence-pack.schema.json)），与 CycloneDX 1.6/1.7 主题及 MLSecOps 控制点 **4 / 7 / 8 / 9** 对齐。

- Schema 文件：[`evidence-pack.schema.json`](../evidence-pack.schema.json) · [`mlsecops-attestation.v1.schema.json`](../mlsecops-attestation.v1.schema.json)（`in-toto` v1 Statement）· [`dsse-envelope.v1.schema.json`](../dsse-envelope.v1.schema.json)（DSSE 信封）
- 填充示例：[示例指南](./evidence-pack.example.md)（`Agentic-MCP` + `Managed-API` + `Pretraining-Distributed` + `in-toto` v1 + `DSSE`）
- 合规性与溯源指南：[标准对齐与 `MLS-*` 配置文件](../../references/zh/STANDARDS-ALIGNMENT.md) · [in-toto、Witness 与 Archivista](../../references/zh/INTOTO-WITNESS-ARCHIVISTA.md)
- 概览：[schemas README](./README.md) · 准入策略：[`policies/cp8_cp9_admission`](../../policies/zh/cp8_cp9_admission.md)

## 顶层结构与字段契约

| 对象 / 字段 | 是否必需 | 关键约束 |
|---|---|---|
| `bomFormat` / `specVersion` / `version` | 是 | `"CycloneDX"`、`"1.6"` 或 `"1.7"`，整数 `>= 1` |
| `metadata` | 是 | 严格格式化的 RFC-3339 `timestamp`（`date-time` + `pattern`）、`systemScope` 枚举值（`Classical-ML`、`LLM-RAG`、`Agentic-MCP`、`Multimodal-Edge`、`Managed-API`、`Pretraining-Distributed`）、`sharedResponsibilityRecord`（`modelOwner`、`platformOwner`、`socOwner`） |
| `lifecycleControlGates` | 是 | `cp4_dataAndRagAclGate.status`（`PASS`/`BLOCK`）、`cp7_adversarialAndRedTeamGate`（`status`、`unreadableArtifactsDetected`、`redTeamPhasesCompleted` `0..8`、`agentMisalignmentScore` `0..1`）、`cp8_releaseDecisionGate`（`decision`：`APPROVED`/`REJECTED`、`approverRole`、`boundToCp9Digest`：`sha256:<64-hex>`） |
| `cryptographicProvenance` | 是 | `cp9_checkpointVerified`（`boolean`）、`signatureMethod`（`minLength: 1`）、可选 `teeAttestationProvider`、可选 `mcpSchemaHashes`（`serverName -> 64-hex SHA-256`） |
| `conformanceProfile` | 可选 | `profileVersion`、`targetLevel`（`1` / `2` / `3`）、匹配 `^MLS-(?:CP\|SC\|DT\|AG\|RT\|TR)-[0-9]{2}$` 的 `controlIds[]` |
| `components` | 可选 | BOM 数组（`name`、`type`、`hashes[]`、`properties[]`，例如 `aisbom:unreadable`） |
| `modelArtifact` | 条件必需 | 除非 `systemScope == "Managed-API"`，否则必需；`sha256Digest`（`sha256:<64-hex>`）、可选 `quantizationReEvaluated`（`AISVS C3.2.2`） |
| `managedApiConfig` | 条件必需 | 当 `systemScope == "Managed-API"` 时必需；`configSnapshotHash`（`sha256:<64-hex>`）、`provider`、`deploymentId`、`region`、`apiVersion` |
| `dataProvenance` | 可选 | `datasetVersion`、`lineageUri`、`piiScanResult`（`PASS`/`FAIL`）、`vectorIndexVersionHash`、`backupRevocationVerified`、`metadataTagsImmutable`（`C8.1.2`）、`embeddingAnomalyQuarantineActive`（`C8.2.2`） |
| `localRunnerConfig` | 可选 | 附录 `E.1.7` 字段（`modelOciDigest`、`modelRegistry`、`engineVersion`、`tcpHostExposed`、`networkIsolated`） |
| `trainingClusterConfig` | 条件必需 | 当 `systemScope == "Pretraining-Distributed"` 时必需（`E.1.8`）；`topology`（`DDP`/`FSDP`/`Zero-3`/`RLHF-PPO`/`DPO`/`Hybrid`）、`collectiveNetworkIsolated`、`workerAttestationVerified`、`checkpointSignedAndDigestBound`、`preferenceDataProvenanceVerified`、`gradientClippingActive`、`intermediateStageValidated`、`dpTrainingApplied`、`rewardModelHackingChecked`（`C3.5.2`） |
| `inferenceConfig` | 可选 | `crossModelKvCacheReuse`、`kvAlignmentControlActive`、`tenantKvPartitioned`、`samplingParamsBounded`（`C11.3.5`） |
| `runtimeAgentConfig` | 条件必需 | 当 `systemScope == "Agentic-MCP"` 时必需（要求 `killSwitchEnabled`、`scopedCredentialsRequired`）；同时定义 `intentGateEnabled`、`pdpTimeoutFailClosed`（`C9.5.8`）、`skillsPinned`（`C9.3.10`–`14`）、`memoryStoreEnabled`、`memoryProvenanceVerified`、`delegationDepthMax`（`0..10`）、`samplingEnabled`、`samplingBudgetCapped`、`mcpLaunchConfigBound`（`C10.4.22`）、`mcpElicitationNoSecrets`（`C10.4.18`）、`senderConstrainedTokensRequired`（`C10.3.5`）以及 `mcpTools[]`（`serverName`、`transport`、`endpoint`、`currentSchemaHash`） |
| `runtimeTelemetry` | 可选 | `siemFeedActive`、`rawPromptLoggingDisabled` |

## 条件 `allOf` 与负向 QA 保证

1. **Managed-API 作用域：** 要求 `managedApiConfig.configSnapshotHash`；不要求 `modelArtifact`。
2. **所有非托管作用域（`Classical-ML`、`LLM-RAG`、`Agentic-MCP`、`Multimodal-Edge`、`Pretraining-Distributed`）：** 要求 `modelArtifact.sha256Digest`。
3. **Agentic-MCP 作用域：** 要求包含 `killSwitchEnabled` 与 `scopedCredentialsRequired` 的 `runtimeAgentConfig`。
4. **Pretraining-Distributed 作用域：** 要求 `trainingClusterConfig`（`topology`、`collectiveNetworkIsolated`、`workerAttestationVerified`、`checkpointSignedAndDigestBound`、`preferenceDataProvenanceVerified`）。
5. **`in-toto` v1 信封（`mlsecops-attestation.v1.schema.json`）：** 验证 `_type == "https://in-toto.io/Statement/v1"`，并通过本地 `referencing.Registry` 依据 `evidence-pack.schema.json` 验证 `predicate`。
6. **严格时间戳验证：** `scripts/verify_repo.py` 通过 `@checker.checks("date-time", raises=ValueError)` 测试结构模式失败**以及**超出有效范围的日历日期（例如 `2026-99-99T00:00:00Z`）。

## 验证

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/evidence-pack.schema.json path/to/evidence-pack.json
python scripts/verify_repo.py
```

请参阅[第 11 章 — 机器可读的证据包](../../chapters-zh/11-governance-evidence.md#机器可读的-evidence-pack)与[附录 E.4](../../chapters-zh/17-appendix-e-implementation-reference.md#e4-evidence-pack-模板)。
