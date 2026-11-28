# CP8 ↔ CP9 准入策略（`cp8_cp9_admission.rego`）

使用 Rego v1 编写的可执行 Conftest/OPA 示例（采用 Conftest 默认评估的 `package main`），实现第 4–16 章的发布与准入控制。

- 源码：[`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) · 单元测试：[`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego)
- 负向夹具：[`testdata/evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json) · [`testdata/evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)
- 概览：[policies README](./README.md) · Kubernetes 配套策略：[`policies/k8s/`](./k8s-README.md)

## 强制执行的规则（故障关闭 / fail closed）

| 控制项 / 章节 | 阻断条件（`deny`） |
|---|---|
| **元数据 / 权责归属** | `metadata.systemScope` 或 `sharedResponsibilityRecord` 责任人（`modelOwner`、`platformOwner`、`socOwner`）缺失或为空 |
| **CP4 / 数据与 RAG ACL** | `cp4_dataAndRagAclGate.status != "PASS"`、`dataProvenance.piiScanResult == "FAIL"`、存在 `vectorIndexVersionHash` 且 `backupRevocationVerified == false`，或 `dataProvenance.metadataTagsImmutable == false`（`AISVS C8.1.2`） |
| **CP7 / 验证与对齐** | `cp7_adversarialAndRedTeamGate.status != "PASS"`、`agentMisalignmentScore > 0.15`、`redTeamPhasesCompleted < 4`（针对 `LLM-RAG`/`Agentic-MCP`）、`unreadableArtifactsDetected == true`，或 `modelArtifact.quantizationReEvaluated == false`（`AISVS C3.2.2`） |
| **CP8 ↔ CP9 摘要绑定** | `decision != "APPROVED"`、`boundToCp9Digest`（`sha256:<64-hex>`）缺失或格式错误、与 `modelArtifact.sha256Digest`（非托管）或 `managedApiConfig.configSnapshotHash`（`Managed-API`）摘要不匹配、缺少 `cp9_checkpointVerified`，或 `signatureMethod` 为占位符（`none`、`n/a`、`na`、`null`、`tbd`） |
| **CycloneDX 组件（第 5 章）** | `aisbom:unreadable == "true"`（不区分大小写）、存在 `MD5`/`SHA-1` 哈希、`SHA-256` 组件哈希格式错误，或 `machine-learning-model` 组件的 SHA-256 列表缺少 `modelArtifact.sha256Digest`（支持多模型 BOM） |
| **本地运行器（`E.1.7`）与遥测** | `localRunnerConfig.tcpHostExposed == true` 且未设置 `networkIsolated == true`，或 `runtimeTelemetry.rawPromptLoggingDisabled == false` |
| **MCP 安全与遮蔽（`MCP09`）** | 服务器未出现在 `mcpSchemaHashes` 中、64 位十六进制哈希固定值/`currentSchemaHash` 格式错误、Schema 哈希漂移（`MCP` rug pull）、重复或存在大小写/空白字符冲突的 `serverName`、明文 `http`/`ws` 传输或伪造的 `http://`/`ws://` 远程端点（排除 `localhost`/`127.0.0.1`/`[::1]`），以及云元数据 SSRF（`169.254.x.x`、`100.100.100.200`、`metadata.google.internal`、`metadata.azure.internal`、`fd00:ec2::254`、`::ffff:169.254.`、`0.0.0.0`） |
| **智能体控制（`ASI02`/`03`/`06`/`07`/`08`、`AISVS`）与 KV** | 在 `Agentic-MCP` 下缺少 `killSwitchEnabled`、`scopedCredentialsRequired` 或 `intentGateEnabled`；存在持久化记忆但未设置 `memoryProvenanceVerified`；`delegationDepthMax > 4`；开启 `samplingEnabled` 但未开启 `samplingBudgetCapped`；启用 `crossModelKvCacheReuse` 但缺少对齐控制 / 租户 KV 分区；对 `pdpTimeoutFailClosed`（`C9.5.8`）、`skillsPinned`（`C9.3.10`–`14`）、`mcpLaunchConfigBound`（`C10.4.22`）或 `mcpElicitationNoSecrets`（`C10.4.18`）显式设为 `false`；或级别 `3` 的 `Agentic-MCP` 未同时启用 `pdpTimeoutFailClosed == true` 与 `skillsPinned == true` |
| **分布式预训练 / RLHF（`E.1.8`）** | 在 `Pretraining-Distributed` 下：缺少 `trainingClusterConfig`、集合通信网络未隔离（`collectiveNetworkIsolated != true`）、计算工作节点未经过证明（`workerAttestationVerified != true`）、检查点未签名及绑定摘要（`checkpointSignedAndDigestBound != true`）、偏好数据溯源未验证（`preferenceDataProvenanceVerified != true`）、缺少 SFT 到 DPO 门禁（`intermediateStageValidated == false`），或 `rewardModelHackingChecked == false`（`C3.5.2`） |
| **合规性配置文件（`MLS-*`）** | 声明了 `conformanceProfile.targetLevel >= 2`，但 `conformanceProfile.controlIds` 中未包含至少一个 `MLS-*` 控制项 ID |

## 本地运行

```bash
conftest verify --policy policies
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
```

请参阅[第 6 章 — 将 CP 8 绑定至 CP 9](../../chapters-zh/06-pipeline.md#将-cp-8-绑定至-cp-9消除-toctou-间隙)与[第 8 章 — 智能体 AI 安全](../../chapters-zh/08-agentic-ai-security.md)。
