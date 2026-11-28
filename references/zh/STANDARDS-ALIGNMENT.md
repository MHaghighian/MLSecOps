# 标准对齐与一致性配置文件

本参考文档汇总了 **MLSecOps 参考模型与实践指南**到外部 AI 安全标准的条款级交叉映射，并提供正式的、可机读验证的 **MLSecOps 一致性配置文件（`MLS-*`）**。

> **边界说明：** 本文档提供独立的社区交叉映射与技术一致性 Schema。它**并非**官方认证方案、规范性 ISO 标准文本的翻印（ISO/IEC 受版权保护文本仅按条款主题引用），亦不构成法律合规性认定。

---

## 1. MLSecOps 一致性配置文件（`MLS-*` 1–3 级）

各控制项在每个发布版本的证据包 `conformanceProfile`（`profileVersion`、`targetLevel` `1 | 2 | 3`、`controlIds`）中声明，其定义位于 [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json)，并可选择性地封装在规范的 **`https://in-toto.io/Statement/v1`** 信封中（[`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json)）。

| 控制项 ID | 最低级别 | 域 | 技术要求 | 可执行强制检查 |
|---|---|---|---|---|
| `MLS-DT-01` | L1 | 数据与 RAG（`CP 4`） | 在训练/摄取前记录数据集血缘 URI、敏感度分级以及 PII 扫描通过结果 | `cp4_dataAndRagAclGate.status == "PASS"`、`dataProvenance.piiScanResult` |
| `MLS-DT-02` | L2 | 数据与 RAG（`CP 4`） | 追踪向量数据库索引哈希；删除/撤销操作覆盖副本、冷备份与快照 | 当设置了 `vectorIndexVersionHash` 时，`cp8_cp9_admission.rego` 检查 `backupRevocationVerified != false` |
| `MLS-SC-01` | L1 | 供应链（`CP 5, 9`） | 在 `CP 8` 审批与 `CP 9` 准入之间绑定密码学 SHA-256 权重摘要（对于 `Managed-API` 则绑定 `configSnapshotHash`） | `cp8_cp9_admission.rego` `boundToCp9Digest` 相等性校验 + `cp9_checkpointVerified` |
| `MLS-SC-02` | L2 | 供应链（`CP 5, 6`） | 具备有效 SHA-256 哈希（禁止 MD5/SHA-1）的 CycloneDX AI-BOM 组件、零 `aisbom:unreadable`、静态模型制品检查 | `cp8_cp9_admission.rego` `components` 规则 + `ai_security_scan.py --model`（`MODEL-*`） |
| `MLS-SC-03` | L3 | 供应链（`CP 8, 9`） | 将发布证据包封装在已签名的 `in-toto` v1 Statement + DSSE（`application/vnd.in-toto+json`）、Witness 步骤集合 / Archivista 图存储与 TEE 溯源中 | `mlsecops-attestation.v1.schema.json`、`dsse-envelope.v1.schema.json`、`--emit-dsse`、`policies/witness/mlsecops-witness-policy.json`、[INTOTO-WITNESS-ARCHIVISTA](INTOTO-WITNESS-ARCHIVISTA.md) |
| `MLS-CP-01` | L1 | 生命周期门禁（`CP 1–8`） | 具名的 `sharedResponsibilityRecord`（`modelOwner`、`platformOwner`、`socOwner`）+ 阻塞性 `CP 4 / 7 / 8` 门禁 | `cp8_cp9_admission.rego` 权责归属与门禁规则 |
| `MLS-CP-02` | L2 | 验证（`CP 7`） | 定量对抗性/红队测试阈值（针对 LLM/Agentic 场景：`agentMisalignmentScore <= 0.15`、`redTeamPhasesCompleted >= 4`） | `cp8_cp9_admission.rego` `CP7` 门禁规则 |
| `MLS-AG-01` | L2 | 智能体与 MCP（`CP 7, 10`） | 终止开关（Kill switch）、受限作用域的非人类身份凭据、`Intent Gate`、有界委托（`<= 4`）以及受限的 MCP 采样 | `cp8_cp9_admission.rego` `runtimeAgentConfig` 规则 + `MCP-SAMP-01` / `MCP-AUTHZ-01` |
| `MLS-AG-02` | L2 | MCP 完整性（`MCP09`） | 在 `mcpSchemaHashes` 中固定 `tools/list` SHA-256 哈希、TLS/非 SSRF 端点、零工具投毒/Unicode 标签走私 | `cp8_cp9_admission.rego` `MCP` 规则 + `ai_security_scan.py --mcp --pins` |
| `MLS-AG-03` | L3 | AISVS 智能体与 MCP 加固 | Intent Gate / PDP 超时 Fail-Closed（`C9.5.8`）、已固定/经审查的智能体技能（`C9.3.10`–`14`）、受绑定的 MCP 启动配置（`C10.4.22`）、远程 `$ref`/深度/秘密诱导防护（`C10.4.13`–`18`）以及量化后安全性复测（`C3.2.2`） | `cp8_cp9_admission.rego` `pdpTimeoutFailClosed`、`skillsPinned`、`mcpLaunchConfigBound`、`mcpElicitationNoSecrets`、`quantizationReEvaluated` + `ai_security_scan.py`（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`） |
| `MLS-RT-01` | L1 | 运行时与服务化（`CP 9, 10`） | 非 root 容器、移除特权能力（dropped capabilities）、通过密钥库管理密钥、本地运行器网络隔离（`E.1.7`）、`rawPromptLoggingDisabled` + SIEM 接入 | `policies/k8s/inference_workload.rego` + `cp8_cp9_admission.rego` |
| `MLS-RT-02` | L2 | KV 与推理隔离 | 多租户 KV 缓存分区与跨模型 KV 复用对齐防护（`PromptPeek`/`KV-Cloak`/`VReparo`） | `inferenceConfig.crossModelKvCacheReuse` + `tenantKvPartitioned` 规则 |
| `MLS-TR-01` | L2 | 分布式训练（`E.1.8`） | 集合通信网络（NCCL/RoCE）隔离、工作节点证明、检查点签名、偏好数据溯源以及 SFT 到 DPO 的中间阶段验证 | `trainingClusterConfig` schema + `cp8_cp9_admission.rego` `Pretraining-Distributed` 规则 |
| `MLS-TR-02` | L3 | 分布式训练（`E.1.8`） | 启用梯度范数裁剪，并在敏感语料上应用差分隐私（`DP-SGD`/`DP-DPO`）隐私预算核算 | `trainingClusterConfig.gradientClippingActive` 与 `dpTrainingApplied` |

> **成熟度强制执行说明：** 在 `policies/cp8_cp9_admission.rego` 中，声明 `conformanceProfile.targetLevel >= 2` 的证据包必须声明非空的 `MLS-*` `controlIds`。

---

## 2. OWASP AISVS（`v1.01` 与 `1.02-dev`，`C1`–`C12` + `Appendix C`）交叉映射

将 **OWASP AI Security Verification Standard (`AISVS v1.01` 与 `1.02-dev`)** 的十二个验证章节（含 `Appendix C: AI for Code Generation`）映射到 MLSecOps 生命周期控制项、章节与可执行检查。

| AISVS 类别 | AISVS 关注重点（`v1.01` / `1.02-dev` 条目 ID） | MLSecOps 控制点 | 主要章节与制品 | 可执行验证 |
|---|---|---|---|---|
| **C1** 训练数据完整性与可追溯性 | 数据溯源、抗投毒能力、PII 脱敏、血缘（`C1.1`–`C1.4`） | `CP 2, 4` | [第 4 章](../../chapters-zh/04-data-security-privacy.md)、[E.1.8](../../chapters-zh/17-appendix-e-implementation-reference.md#e18-预训练与分布式微调集群ddp-fsdp-rlhf-dpo) | `cp4_dataAndRagAclGate`、`dataProvenance`、`preferenceDataProvenanceVerified` |
| **C2** 输入验证 | 提示词注入过滤、解析器加固、模态输入边界（`C2.1`–`C2.4`） | `CP 7, 10` | [第 7 章](../../chapters-zh/07-llm-rag-security.md)、[第 12 章](../../chapters-zh/12-threat-control-tools-map.md) | `ai_security_scan.py`（`MCP-UNI-01`、`MCP-POISON-01`、`MODEL-GGUF-SSTI`） |
| **C3** 模型生命周期管理与变更控制 | 变更发起、量化后安全性复测（`C3.2.2`）、RL 奖励黑客检查（`C3.5.2`）、退役 | `CP 1, 5, 6, 7, 8, 9` | [第 5 章](../../chapters-zh/05-model-artifact-supply-chain.md)、[第 6 章](../../chapters-zh/06-pipeline.md)、[第 11 章](../../chapters-zh/11-governance-evidence.md) | `cp8_releaseDecisionGate.boundToCp9Digest`、`quantizationReEvaluated`、`intermediateStageValidated`、`rewardModelHackingChecked` |
| **C4** 基础设施、配置与部署安全 | 服务化隔离、GPU 内存卫生、Pod 安全、网络策略（`C4.3.6`–`C4.3.7`） | `CP 9, 10` | [第 16 章](../../chapters-zh/16-kubernetes-deployment-reference.md)、[E.1.3](../../chapters-zh/17-appendix-e-implementation-reference.md#e13-自托管-llmkubernetes-上的-vllmkserve)、[E.1.7](../../chapters-zh/17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner) | `policies/k8s/inference_workload.rego`、`localRunnerConfig`、`collectiveNetworkIsolated` |
| **C5** AI 组件与用户的访问控制及身份认证 | 受限作用域的 NHI 凭据、RAG 检索 ACL、服务端点鉴权 | `CP 4, 8, 10` | [第 4 章](../../chapters-zh/04-data-security-privacy.md)、[第 8 章](../../chapters-zh/08-agentic-ai-security.md)、[第 16 章](../../chapters-zh/16-kubernetes-deployment-reference.md) | `scopedCredentialsRequired`、K8s `VLLM_API_KEY`/`--api-key` 规则、`MCP-AUTHZ-01` |
| **C6** 模型供应链安全 | 权重序列化扫描、AI-BOM、Cosign/`in-toto` 溯源 | `CP 3, 5, 9` | [第 5 章](../../chapters-zh/05-model-artifact-supply-chain.md)、[`schemas/`](../../schemas/zh/README.md) | `MODEL-*` 检查（`PKL`、`ZIP`、`ST`、`ONNX`、`NPY`）、`mlsecops-attestation.v1.schema.json` |
| **C7** 模型行为、输出控制与安全保障 | 动作拒绝强耦合（`C7.1.3`）、出站 Markdown/图片外泄与同形字符（`C7.3.3`–`3.4`）、基于检索元数据的引用（`C7.4.2`） | `CP 7, 10` | [第 7 章](../../chapters-zh/07-llm-rag-security.md)、[第 12 章](../../chapters-zh/12-threat-control-tools-map.md) | `cp7_adversarialAndRedTeamGate`（`agentMisalignmentScore`、`redTeamPhasesCompleted`）、`MODEL-SSTI-01` |
| **C8** 记忆、嵌入与向量数据库安全 | 不可变 ACL/租户文档元数据（`C8.1.2`）、离群嵌入向量隔离（`C8.2.2`）、备份清除 | `CP 4, 7, 10` | [第 4 章](../../chapters-zh/04-data-security-privacy.md)、[第 7 章](../../chapters-zh/07-llm-rag-security.md)、[第 8 章](../../chapters-zh/08-agentic-ai-security.md) | `vectorIndexVersionHash`、`backupRevocationVerified`、`metadataTagsImmutable`、`embeddingAnomalyQuarantineActive`、`memoryProvenanceVerified`、`tenantKvPartitioned` |
| **C9** 编排与智能体安全 | Intent Gate PDP 超时 Fail-Closed（`C9.5.8`）、已固定/经审查技能（`C9.3.10`–`14`）、有界委托、HITL 终止开关 | `CP 7, 8, 10` | [第 8 章](../../chapters-zh/08-agentic-ai-security.md)、[AARM 对齐](AARM-ALIGNMENT.md) | `killSwitchEnabled`、`intentGateEnabled`、`pdpTimeoutFailClosed`、`skillsPinned`、`delegationDepthMax <= 4` |
| **C10** 模型上下文协议（MCP）安全 | Schema 固定（`MCP09`）、DNS 重绑定与发送方约束令牌（`C10.3.3`、`C10.3.5`）、`$ref` SSRF / 深度 DoS（`C10.4.13`–`15`）、无秘密 Elicitation（`C10.4.18`）、启动配置同意（`C10.4.22`） | `CP 7, 9, 10` | [第 8 章](../../chapters-zh/08-agentic-ai-security.md)、[第 13 章](../../chapters-zh/13-case-studies.md) | `mcpSchemaHashes`、`mcpLaunchConfigBound`、`mcpElicitationNoSecrets`、`senderConstrainedTokensRequired`、`MCP-*`（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`、`MCP09-SHADOW-*`、`MCP-SSRF-01`） |
| **C11** 对抗鲁棒性与抗攻击能力 | 逃逸/后门测试、KV 侧信道、有界采样参数（`C11.3.5`）、RLHF 梯度/偏好边界 | `CP 2, 7` | [第 3 章](../../chapters-zh/03-threat-landscape.md)、[第 7 章](../../chapters-zh/07-llm-rag-security.md)、[E.1.8](../../chapters-zh/17-appendix-e-implementation-reference.md#e18-预训练与分布式微调集群ddp-fsdp-rlhf-dpo) | `gradientClippingActive`、`samplingParamsBounded`、`crossModelKvCacheReuse` + `kvAlignmentControlActive` |
| **C12** 监控、日志与异常检测 | AI SIEM 接入、隐私安全遥测（禁止原始提示词记录）、事件响应触发器 | `CP 10` | [第 10 章](../../chapters-zh/10-monitoring-soc-ir.md)、[E.5](../../chapters-zh/17-appendix-e-implementation-reference.md#e5-运维剧本) | `runtimeTelemetry.siemFeedActive`、`rawPromptLoggingDisabled` |
| **Appendix C** 代码生成 AI（`AC.1`–`AC.14`） | 仓库作用域受限的代码生成智能体、IDE/智能体会话日志凭据/PII 扫描（`AC.3.7`、`AC.8`）、未固定 `npx`/`uvx` 命令防护 | `CP 6, 8, 10` | [第 8 章](../../chapters-zh/08-agentic-ai-security.md)、[第 12 章](../../chapters-zh/12-threat-control-tools-map.md) | `ai_security_scan.py --mcp`（`MCP09-SHADOW-01`、`MCP-SEC-01`、`MCP-EXEC-01`）+ `mcpLaunchConfigBound` |

---

## 3. CSA MAESTRO 七层架构交叉映射

将**云安全联盟（CSA）MAESTRO** 七层智能体威胁建模栈映射到 MLSecOps 生命周期控制项。

| MAESTRO 层级 | 范围 | MLSecOps 控制项与制品 |
|---|---|---|
| **第 1 层：基础模型（Foundation Models）** | 基础权重、对齐稳定性、跨模型 KV 安全、预训练/DPO 后门 | [第 5 章](../../chapters-zh/05-model-artifact-supply-chain.md)、[第 7 章 KV 安全](../../chapters-zh/07-llm-rag-security.md)、[E.1.8](../../chapters-zh/17-appendix-e-implementation-reference.md#e18-预训练与分布式微调集群ddp-fsdp-rlhf-dpo) |
| **第 2 层：数据运营（Data Operations）** | 语料血缘、PII 分级、RAG ACL、向量备份撤销、偏好数据集 | [第 4 章](../../chapters-zh/04-data-security-privacy.md)、`CP 4`、`dataProvenance` |
| **第 3 层：智能体框架（Agent Frameworks）** | Intent Gate、有界委托、持久化记忆完整性、`samplingBudgetCapped` | [第 8 章](../../chapters-zh/08-agentic-ai-security.md)、`runtimeAgentConfig`、[AARM 对齐](AARM-ALIGNMENT.md) |
| **第 4 层：部署基础设施（Deployment Infrastructure）** | Kubernetes Pod 安全、非 root 服务化、NCCL 集合通信隔离、DMR 本地隔离 | [第 16 章](../../chapters-zh/16-kubernetes-deployment-reference.md)、`policies/k8s/inference_workload.rego`、`localRunnerConfig` |
| **第 5 层：评估与可观测性（Evaluation and Observability）** | 红队门禁（`CP 7`）、未对齐评分、隐私保护型 SOC/SIEM 遥测 | [第 10 章](../../chapters-zh/10-monitoring-soc-ir.md)、[第 12 章](../../chapters-zh/12-threat-control-tools-map.md)、`runtimeTelemetry` |
| **第 6 层：安全与合规（Security and Compliance）** | 密码学发布绑定（`CP 8 ↔ CP 9`）、证据包、`in-toto` Statement v1、ISO 42001/27090 | [第 6 章](../../chapters-zh/06-pipeline.md)、[第 11 章](../../chapters-zh/11-governance-evidence.md)、[`mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) |
| **第 7 层：智能体生态（Agent Ecosystem）** | MCP 服务器注册/固定（`MCP09`）、跨服务器名称冲突检查、外部工具 SSRF/TLS 防护 | [第 8 章](../../chapters-zh/08-agentic-ai-security.md)、`ai_security_scan.py --mcp`、`mcpSchemaHashes` |

---

## 4. ISO/IEC 27090:2026、ISO/IEC 42001:2023、NIST AI RMF 与 MITRE ATLAS 桥接

| 治理 / 风险条款 | ISO/IEC 27090:2026 关注重点 | ISO/IEC 42001:2023 (AIMS) | NIST AI RMF 1.0 功能 | MITRE ATLAS 核心锚点 | MLSecOps 控制点与验证 |
|---|---|---|---|---|---|
| 上下文、范围与问责 | Clause 5（安全目标与上下文） | Clauses 4–5（上下文、领导作用、角色） | **Govern**（`GV-1`、`GV-3`） | —（范围边界） | `CP 1` + `metadata.sharedResponsibilityRecord` |
| 风险评估与威胁建模 | Clauses 6.2–6.5（投毒、逃逸、MIA、反演） | Clauses 6.1, 8.2（风险评估与影响） | **Map**（`MP-2`、`MP-4`、`MP-5`） | `AML.TA0002`、`AML.T0020`、`AML.T0015` | `CP 2, 3, 4` + [第 2 章](../../chapters-zh/02-scope-risk-threat-model.md) + `E.3` |
| 数据、偏好与供应链溯源 | Clause 6.2 及 Annex B/C（数据与分布式训练） | Clause 8.4 及 Annex B.7（数据管理） | **Govern**（`GV-SC`）/ **Map** | `AML.T0010`、`AML.T0018` | `CP 4, 5, 9` + `in-toto` v1 + `MODEL-*` 检查 |
| 验证、对抗性测试与权衡 | Clauses 6.6–6.11 及 Clause 7（缓解权衡） | Clauses 8.3, 9.1（验证与评估） | **Measure**（`MS-2`、`MS-4`） | `AML.T0043`、`AML.T0051`、`AML.T0054` | `CP 7`（`agentMisalignmentScore`、红队测试阶段） |
| 发布准入、运行时 SOC 与持续改进 | Annex A/B（部署与运行时监控） | Clauses 9.2, 10（审计与持续改进） | **Manage**（`MG-1`–`MG-4`） | `AML.TA0011`、`AML.T0040`、`AML.T0057` | `CP 8 ↔ CP 9` + `CP 10`（`E.5` 剧本与遥测） |
