# 第 15 章：总结与附录

## 总结

`MLSecOps` 旨在应对这样一个现实：AI 系统并不仅仅是传统软件。它们涉及数据、模型、`Artifact`、提示词（Prompt）、`RAG`、记忆（Memory）、工具（Tool）、智能体（Agent）以及概率性行为。因此，AI 系统的安全必须贯穿整个生命周期进行分布式布防。

在本指南中，安全始于数据层，延伸至模型与供应链，通过生命周期控制点与发布决策进行治理，借助护栏与遥测技术在 `Runtime` 阶段持续防护，并最终通过 `Evidence Pack` 与治理体系实现可审计性。

### 参考与来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）
- NIST AI RMF 1.0

**实施指南（本指南）**
- [生命周期概览](01-intro.md#生命周期概览)（第 1 章）
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [什么是 Evidence Pack？](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）

## 核心原则

| 原则 | 说明 |
|---|---|
| 安全是持续的过程 | 仅在发布前执行一次测试远远不够。 |
| 数据是安全资产 | 被投毒或包含敏感信息的数据会导致模型本身变得不安全。 |
| 模型必须可追溯 | 缺少来源证明（Provenance）和签名的模型是不可信的。 |
| 运行时至关重要 | 许多 LLM 和 Agent 攻击都发生在运行时（Runtime）。 |
| 证据必须自动化生成 | 事件发生后再进行人工审计是不可靠的。 |

> **最后审阅时间：** 2026 年 11 月。本指南反映了截至 2026 年底发布的框架与研究。鉴于 LLM 和 Agentic AI 的快速发展，读者应定期查阅 `OWASP LLM Top 10`、`MITRE ATLAS`、`NIST IR 8596` 以及 CycloneDX 标准的最新更新。

### 参考与来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)
- MITRE ATLAS
- CycloneDX AI/ML 扩展规范

**实施指南（本指南）**
- [MLSecOps 原则](01-intro.md#mlsecops-原则)（第 1 章）

## 精简检查清单

| 领域 | 问题 |
|---|---|
| 数据 | 是否已明确定义数据来源、版本、责任人和敏感级别？ |
| 模型 | 模型是否已经过扫描、测试并完成签名？ |
| 供应链 | 是否已生成 `SBOM/AI-BOM`？ |
| 生命周期控制 | 当关键指标不达标时，必需的决策点是否会阻断发布或触发升级审批？ |
| RAG | 是否在检索时强制执行访问控制列表（ACL）？ |
| Agent | 每一次工具调用是否都经过 `Intent Gate`（意图闸门）？ |
| MCP | MCP 服务器是否已纳入白名单、完成扫描并通过网关进行路由？ |
| Shadow AI（影子 AI） | 威胁模型与 AI 可接受使用政策（AI-AUP）是否覆盖未经批准的 LLM 使用行为？ |
| K8s / 基础设施 | 推理命名空间是否通过 NetworkPolicy 和签名镜像准入控制进行隔离？ |
| 运行时 | 提示词、响应、检索内容与工具调用是否均已记录日志？ |
| SOC | AI 安全事件是否已接入 SIEM？ |
| 治理 | 是否存在可审计的 Evidence Pack（证据包）？ |

### 参考与来源映射

**框架与标准**
- NIST AI RMF：Map（映射）/ Govern（治理）（控制覆盖检查清单）

**实施指南（本指南）**
- [最低安全基线](06-pipeline.md#最低安全基线)（第 6 章）
- [生产运维检查清单](#生产运维检查清单)（本章）

## 生产运维检查清单

本检查清单用于补全最低安全基线与 `Day-2` 日常运维要求。如果时间有限，请优先落实 `MUST` 级别生命周期控制项以及 `Runtime/SOC` 控制项。每一项控制都必须明确责任人、执行频率和留存证据。

### 最小 RACI

| 活动 | R（执行者） | A（最终负责人） | C（咨询方） | I（知会方） |
|---|---|---|---|---|
| 威胁建模 | 产品安全团队 | CISO / AI 负责人 | 法务、数据治理团队 | 工程负责人 |
| 生命周期决策控制 | MLOps | 平台工程经理 | 安全团队 | 模型负责人 |
| 运行时护栏 | 平台团队 / AppSec | 模型负责人 | SOC | 隐私团队 |
| SOC 告警 / 事件响应（IR） | SOC 分析师 | SOC 经理 | 安全团队、MLOps | 发生数据泄露时知会法务 |
| Evidence Pack / 审计 | MLOps | 合规团队 | 安全团队 | 内部审计 |

### 数据与隐私

| 控制项 | 责任人 | 执行频率 | 证据 |
|---|---|---|---|
| `Data Contract` 与 `Schema Validation` | 数据工程师 | 每个新数据集 | `MLflow/DVC` 中的校验报告 |
| `PII Detection & Masking`（PII 检测与脱敏） | 数据治理团队 | 每次数据接入 | 脱敏日志与审计抽样记录 |
| `Membership Inference`（成员推理）评估 | 安全团队 + ML 团队 | 每年一次或高风险模型上线后 | 隐私测试报告 |
| `Differential Privacy`（差分隐私）审计 | 隐私官 | 每年一次 | DP 配置文档 |

### 模型与供应链

| 控制项 | 责任人 | 执行频率 | 证据 |
|---|---|---|---|
| 加载时执行 `ModelScan` | MLOps | 每次构建 | ModelScan 报告 |
| `SBOM/AI-BOM` | MLOps | 每次构建 | `CycloneDX` 文件或等效产物 |
| 签名与验签 | MLOps | 每次部署 | `Cosign Attestation`（签名证明） |
| `ART / Adversarial Test` 与 ASR 验收 | 安全团队 | 每个新模型 | ART 报告以及 ASR 与基线对比结果 |
| 密钥托管于 `Vault/KMS` | 平台团队 | 每个密钥周期 | 访问审计日志 |

### 生命周期控制、CT、RAG 与 Agent

| 控制项 | 责任人 | 执行频率 | 证据 |
|---|---|---|---|
| 版本化威胁模型 | 产品安全团队 | 每个新 AI 服务及每年一次 | 威胁模型文档 |
| 无未记录例外的发布决策 | MLOps | 每次发布 | 决策日志 |
| LLM 安全验证 | 安全团队 | 每次 LLM 发布 | 红队测试报告及指标与基线对比 |
| 带金丝雀发布与安全回归测试的 CT（持续训练） | MLOps | 每次重训练 | 金丝雀日志及基线对比结果 |
| RAG 白名单与重建索引运行手册 | ML 工程师 | 每个新数据源 | 索引哈希与回归测试结果 |
| Agent 意图闸门、HITL 与熔断开关（Kill Switch） | AppSec | 每次 Agent 发布 | 策略测试与运维手册 |
| 工具输出闸门 | AppSec | 每次 Agent 发布 | 恶意 JSON/Markdown 测试结果 |
| 多 Agent 调用深度与逐跳 PEP | 架构师 | 每次新编排图上线 | 架构图与越权测试结果 |
| MCP 服务器静态扫描 | 安全团队 | 每次 MCP 服务器发布 | 纳入 Evidence Pack 的静态扫描报告（JSON/PDF）——基于能力检测；工具示例见第 7/12 章 |
| MCP 网关与 Schema 固定（Schema Pin） | 平台团队 | 每次 MCP 服务器变更 | 网关配置 + 哈希日志 |
| Shadow AI 可接受使用政策（AI-AUP）与发现 | 治理团队 | 每季度 + 员工入职时 | CASB 报告、例外登记册 |

### 运行时、云原生与 SOC

| 控制项 | 责任人 | 执行频率 | 证据 |
|---|---|---|---|
| `Inference Gateway`（推理网关）与护栏 | 平台团队 | 持续 | 阻断/放行指标 |
| `K8s RBAC` 与 `NetworkPolicy` | 平台团队 | 每次集群变更 | Git 中的清单文件 —— 见[第 16 章](16-kubernetes-deployment-reference.md) |
| Kyverno 签名镜像准入控制 | 平台团队 | 每次集群变更 | Git 中的 ClusterPolicy |
| MCP 工作站审计（Agent Scan） | 安全团队 | 每月 / IDE 策略变更时 | 扫描报告 |
| Shadow AI 的 CASB/DLP 规则 | 安全团队 | 持续 | 告警样本 + AI-AUP 例外记录 |
| `Service Mesh mTLS/AuthZ` | 平台团队 | 每次服务变更 | 服务网格策略 |
| 多租户隔离 | 架构师 | 每个新租户 | 架构图与渗透测试报告 |
| 遥测接入 SIEM 与 ATLAS 规则 | SOC | 持续 | 示例告警与应急剧本 |
| 区分数据漂移与对抗漂移的独立应急剧本 | SOC | 每季度 | 更新后的运维手册 |
| 规则调优与误报（FP）复盘 | SOC | 每月 | 误报率报告 |
| P1/P2 事件 SLA | SOC 经理 | 每次事件 | 含确认时间与遏制时间的工单 |

### 治理与 Evidence Pack

| 控制项 | 责任人 | 执行频率 | 证据 |
|---|---|---|---|
| 每次部署生成完整的 Evidence Pack | MLOps | 每次部署 | 已签名的证据包 |
| Git 中的安全测试套件与回归基线 | 产品安全团队 | 每次控制项或护栏变更 | 测试套件哈希及与基线对比得分 |
| 防篡改存储 | 安全团队 | 季度审计 | 对象锁（Object Lock）与签名验证记录 |
| 事件发生时的提示词追踪与快照 | SOC | 每次事件 | 工单与存证产物 |
| 高严重级别事件的强制事后复盘（Postmortem） | 工程经理 | 每次事件 | 事后复盘文档 |

### 参考与来源映射

**框架与标准**
- ISO/IEC 42001：运营控制与问责主题
- NIST AI RMF：Govern（治理）/ Manage（管理）

**实施指南（本指南）**
- [职责划分](11-governance-evidence.md#职责分工)（第 11 章）
- [事件响应](10-monitoring-soc-ir.md#事件响应)（第 10 章）
- [Kubernetes 部署参考](16-kubernetes-deployment-reference.md)（第 16 章）

**运维与适用范围说明**
- *RACI 矩阵、执行频率与证据列均为示例性运维模式——请根据贵组织架构进行调整*

## 简明术语表

本指南中常用术语如下：

| 术语 | 含义 |
|---|---|
| `MLSecOps` | 将安全实践应用于 ML 与 AI 系统的全生命周期 |
| `RAG` | 检索相关文档并将其注入模型上下文的技术 |
| `Prompt Injection` | 试图通过恶意指令改变模型行为的攻击方式 |
| `Artifact` | 可存储的构建或训练产物，如模型、数据集、容器镜像或清单文件 |
| `Provenance` | 资产的来源与构建路径；包含数据、代码、依赖项及构建过程 |
| `Evidence Pack` | 关于模型构建、测试、发布与运行时的可审计证据集合 |
| `Control point (CP)` | 编号的生命周期步骤（1–10），用于产出证据或作出控制决策（[第 6 章](06-pipeline.md)） |
| `Release decision` | 在 **CP 4、7 或 8** 执行的阻断式策略放行/拒绝决策（CP 7 在成熟度 2 级及以上为阻断式） |
| `Integrity checkpoint` | **CP 9** —— 当缺失签名/证明/验签或托管 API 配置证据时阻断**存储/部署**；它不是第四个策略发布决策 |
| `Maturity Level` | [第 14 章](14-maturity-roadmap.md)中的项目成熟度等级（0–3）；不构成合规认证声明 |
| `Guardrail` | 在运行时对模型输入、输出或行为施加的控制措施 |
| `Intent Gate` | 在 Agent 执行操作或调用工具前的授权控制闸门 |
| `Output Gate` | 在将模型或工具输出传递给下游前进行的审查与校验 |
| `Tool Abuse` / `Tool Misuse` | 同一概念的两种名称；在 `OWASP ASI` 中对应 `ASI02` |
| `ASR` | `Attack Success Rate` —— 相对于基线的对抗攻击成功率 |
| `Security Decision Point` | 决定放行、阻断、升级审批或以书面风险接受方式通过发布的决策点 |
| `Fail-closed` | 当控制项或闸门未定义或发生故障时，系统默认阻断而非放行 |
| `Baseline` (metrics) | 用于对比模型与回归测试的已签名参考版本或指标 —— **不同于**“最低安全基线”（第 6 章 / 快速入门中的 MUST 控制集合） |
| `Minimum security baseline` | 按成熟度等级划分的 MUST 控制集合（1 级为书面记录的 CP 4/8 + 记录的 CP 7 + CP 9；2 级及以上为阻断式 4/7/8 + CP 9） |
| `Attestation` | 证明某项产物是按照指定流程与策略构建的数字证明文件 |
| `SBOM` | 软件组件清单（软件包、版本、依赖关系） |
| `AI-BOM` / `ML-BOM` | AI 组件清单，包含数据、基础模型、评估指标与训练证据 |
| `Policy-as-Code` | 将安全策略转化为可在发布工作流或运行时中执行的规则代码 |
| `Tamper-evident` | 任何未经授权的修改均可被检测到的存储或签名机制 |
| `HITL` | `Human-in-the-Loop` —— 高风险操作的人工审批机制 |
| `Canary Deployment` | 将新模型逐步发布到一小部分真实流量上的灰度发布策略 |
| `Data Drift` | 数据或向量嵌入分布相对于训练基线发生的变化 |
| `Adversarial Drift` | 运行时攻击行为的变化；通常伴随可疑的提示词或工具调用模式 |
| `Schema Validation` | 检查 JSON 结构、强类型字段及键白名单 |
| `Content-policy Enforcement` | 对提示词或输出执行放行、阻断或脱敏操作 |
| `Content Safety Check` | 检测文本中的恶意指令，例如“忽略此前指令（ignore previous）” |
| `Action-policy Verification` | 使用 `OPA/Cedar` 等策略引擎核验计划调用的工具是否合规 |
| `Constrained Decoding` | 在分词器（Tokenizer）层级对输出施加限制，例如 JSON 模式或语法约束 |
| `Semantic Consistency Check` | 在 RAG 中核验模型响应与检索上下文之间的一致性 |

### 参考与来源映射

**实施指南（本指南）**
- 术语与[第 1 章](01-intro.md)、[第 6 章](06-pipeline.md)、[第 9 章](09-anti-patterns.md)及[第 11 章](11-governance-evidence.md)保持一致

**运维与适用范围说明**
- *术语表定义旨在统一本参考模型内部的专业术语，而非作为外部规范性标准。*

## 附录 A：威胁、控制措施与工具参考卡

本参考卡是第 12 章对照表的汇总完整版，在此重复列出以便作为独立速查表使用。各项控制措施的详细说明与分层工具映射请参阅第 12 章。

> 权威来源：[第 12 章](12-threat-control-tools-map.md)；此处复制以便独立使用 —— 请保持同步。

| 威胁 | 框架 | 攻击面 | 生命周期 | 阶段 | 风险 | 主要控制措施 | 工具/阶段 |
|---|---|---|---|---|---|---|---|
| `Prompt Injection` | `LLM01` | 提示词 | 部署/监控 | 执行阶段 | 严重 | 网关 + 设计隔离 + 测试 | 运行时 / 第 7 章 |
| `Sensitive Data Leak` | `LLM02` | 提示词/模型 | 监控 | 执行阶段 | 高 | 输出内容审核 | 网关 |
| `Supply Chain Attack` | `LLM03` | 模型/基础设施 | 训练/部署 | 预发布阶段 | 严重 | 签名与扫描 | 加载阶段 |
| `Data Poisoning` | `ML02` | 数据 | 训练 | 预发布阶段 | 高 | 数据集校验 | 控制点 4 |
| `Model Poisoning / Backdoor` | `ML10` | 模型 | 训练 | 预发布阶段 | 严重 | 后门测试 | `ART` |
| `Adversarial Evasion` | `ML01` | 模型 | 部署 | 执行阶段 | 高 | 鲁棒性与 ASR 验证 | 安全验证 |
| `Model Artifact RCE` | — | 模型/基础设施 | 部署 | 预发布阶段 | 严重 | `ModelScan` | 加载阶段 |
| `Retrieval Poisoning` | `LLM04` *（RAG 语料投毒）* | 数据/提示词 | 部署 | 执行阶段 | 高 | 白名单入库 | RAG |
| `Embedding Poisoning` | `LLM08` | 数据 | 训练/部署 | 预发布阶段 | 高 | 数据源卫生治理 | RAG |
| `Cross-tenant Leakage` | 架构/基础设施（关联 `LLM08`） | 基础设施 | 部署 | 执行阶段 | 严重 | 物理隔离 | 多租户 |
| `System Prompt Leakage` | `LLM07` | 提示词 | 部署/监控 | 执行阶段 | 严重 | 输出闸门 | 网关 |
| `Unbounded Consumption` | `LLM10` | API | 监控 | 执行阶段 | 中 | 速率限制 | 网关 |
| `Gradient Leakage` | — | 数据 | 训练 | 预发布阶段 | 高 | 安全聚合 | 联邦学习 |
| `Tool Misuse` | `ASI02` | 工具 | 监控 | 执行阶段 | 高 | `Intent Gate` | Agent |
| `Model Collapse` | — | 模型 | 训练 | 预发布阶段 | 中 | 多样性评估 | 安全验证 |
| `Overrefusal` | LLM | 提示词 | 监控 | 执行阶段 | 中 | 阈值调优 | 网关 |
| `Agent Memory Poisoning` | ASI | 工具/提示词 | 监控 | 执行阶段 | 高 | 净化处理与 TTL | 记忆模块 |
| `Tool Output Injection` | `ASI/LLM01` | 工具 | 监控 | 执行阶段 | 高 | `Output Gate` | Agent |
| `Multi-Agent Escalation` | ASI | 工具 | 监控 | 执行阶段 | 高 | 逐跳 PEP | 多 Agent |
| `MCP Tool Poisoning` | `MCP03`/MCP09 | 工具 | 部署/监控 | 执行阶段 | 严重 | 网关 + Schema 固定 | `mcps-audit`、网关 |
| `Shadow MCP Server` | MCP09 | 工具/IDE | 监控 | 执行阶段 | 高 | 白名单 + Agent Scan | 工作站审计 |
| `Shadow AI Data Exfil` | 治理 | 提示词 | 监控 | 执行阶段 | 严重 | AI-AUP + 企业网关 | CASB/DLP |
| `K8s Inference Exposure` | 基础设施 | 基础设施 | 部署 | 预发布阶段 | 严重 | RBAC + NetworkPolicy | 第 16 章清单 |

### 参考与来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)
- OWASP ML Top 10
- OWASP Agentic（`ASI02`）
- OWASP MCP Top 10（`MCP03`、`MCP09`）

**实施指南（本指南）**
- [主要映射关系](12-threat-control-tools-map.md#主要映射)（第 12 章）；本附录保留副本供独立查阅

## 附录 B：MITRE ATLAS 映射

用于第 10 章 SOC 分析与第 12 章控制导向映射的详细 `MITRE ATLAS` 对应关系已在对应章节提供；下表为汇总参考。

> 权威来源：[第 12 章](12-threat-control-tools-map.md)；此处复制以便独立使用 —— 请保持同步。

| 威胁 | 技术 | ID |
|---|---|---|
| `Prompt Injection` | `LLM Prompt Injection` | `AML.T0051` |
| `Jailbreak` | `LLM Jailbreak` | `AML.T0054` |
| `Data Poisoning` | `Poison Training Data` | `AML.T0020` |
| `Model Extraction` | `Exfiltration via AI Inference API` | `AML.T0024` |
| `Adversarial Evasion` | `Evade AI Model` | `AML.T0015` |
| `Supply Chain` | `Publish Poisoned Models` | `AML.T0058` |
| `RAG Poisoning` | `RAG Poisoning` | `AML.T0070` |
| `Retrieval Content Crafting` | `Retrieval Content Crafting` | `AML.T0066` |
| `Memory Poisoning` | `AI Agent Context Poisoning` | `AML.T0080` |
| `Tool Abuse` | `AI Agent Tool Invocation` | `AML.T0053` |
| `AI Reconnaissance` | `Discover AI Agent Configuration` | `AML.T0084` |
| `LLM Data Leakage` | `LLM Data Leakage` | `AML.T0057` |
| `Agent-tool Exfiltration` | `Exfiltration via AI Agent Tool Invocation` | `AML.T0086` |
| AI 蠕虫传播*（新兴威胁）* | LLM 提示词自我复制（最接近匹配）；相关 RAG/上下文投毒 | `AML.T0061` |
| 模型资源滥用 | `Cost Harvesting` | `AML.T0034` |

> **附录编号说明：** 附录 C 曾在早期草稿中保留，并于 v0.1.2 版本中移除。编号直接跳转至附录 D，以避免重新编号现有交叉引用。**附录 E**（实施参考）为独立章节：[17-appendix-e-implementation-reference.md](17-appendix-e-implementation-reference.md)。

### 参考与来源映射

**框架与标准**
- MITRE ATLAS：表中引用的技术条目（例如 `AML.T0051`、`AML.T0020`、`AML.T0066`、`AML.T0070`、`AML.T0034`）

**实施指南（本指南）**
- [MITRE ATLAS 映射](12-threat-control-tools-map.md#mitre-atlas-映射)（第 12 章）
- [使用 MITRE ATLAS 进行威胁分析](10-monitoring-soc-ir.md#使用-mitre-atlas-进行威胁分析)（第 10 章）

## 附录 D：托管 AI 服务安全参考

当组织使用服务商托管的模型（Azure OpenAI、Amazon Bedrock、Google Vertex AI 或类似服务）且无法控制基础模型权重时，请使用本检查清单。

### 责任共担

| 服务商通常负责管理 | 客户必须负责管理 |
|---|---|
| 基础模型、平台补丁更新、服务商内置安全功能 | 提示词/RAG 数据边界、租户鉴权（AuthZ）、网关、DLP、密钥、日志记录、事件响应（IR） |
| 平台 SLA 与区域化部署选项 | 配置审查、已启用的安全设置、控制点 8–9 的证据留存 |

### 投产前检查清单

- [ ] 在威胁模型中记录责任共担边界（[第 2 章](02-scope-risk-threat-model.md#托管-ai-服务安全参考)）
- [ ] 记录已批准的模型/部署 ID、区域及 API 版本（控制点 9）
- [ ] 部署企业网关或 API 代理；应用代码中不得硬编码或存放长期有效密钥
- [ ] 在提示词入口与响应出口部署 DLP
- [ ] 配置 RAG 入库白名单与检索时访问控制列表（ACL）
- [ ] 在控制点 7 运行提示词注入与数据泄露测试套件（[第 7 章验证方法](07-llm-rag-security.md#llm-验证方法)）
- [ ] 将运行时日志接入 SIEM 并配置留存策略与访问控制
- [ ] 如启用了 Agent/工具：落实[第 8 章](08-agentic-ai-security.md)控制措施（Intent Gate、受限作用域工具、HITL）
- [ ] Shadow AI 策略禁止将同等级敏感数据输入未经批准的消费级工具（[第 11 章](11-governance-evidence.md#影子-ai-治理)）

### Evidence Pack 字段（托管 API）

| 字段 | 示例 |
|---|---|
| `provider` | `azure-openai`, `bedrock`, `vertex` |
| `model_deployment_id` | 部署或端点名称 |
| `region` | `eastus`, `eu-west-1` |
| `api_version` | 服务商 API 版本字符串 |
| `config_snapshot_hash` | 安全/内容过滤设置的快照哈希 |
| `gateway_policy_version` | 内部网关规则集版本 |
| `security_validation_report` | 控制点 7 测试报告 URI |
| `release_decision` | 控制点 8 审批记录 |

### OWASP v1 发布就绪度（社区指南）

本指南是一份**社区参考资料**，而非 OWASP 官方出版物。在对外提交或发布主要版本前，审阅者应确认以下事项：

1. 第 1、6、9、11 章之间的术语已对齐（生命周期**控制点**与**发布决策**）
2. 第 1 章已阐明与 OWASP 的关系；不存在隐含的 OWASP 官方背书
3. 工具示例均已标注为参考性（informative）；具体命令仅收录于第 12 章附录
4. 案例研究已明确标注“有据可查（documented）”与“示例性（illustrative）”（第 13 章）
5. 已为非模型训练受众群体补充托管 AI 与 Agent 路径文档
6. 已更新 `CHANGELOG.md` 与 README 中的版本号

### 参考与来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)
- 云服务商责任共担模型（Azure、AWS、Google —— 厂商文档）

**实施指南（本指南）**
- [托管 AI 服务安全参考](02-scope-risk-threat-model.md#托管-ai-服务安全参考)（第 2 章）
- [LLM 验证方法](07-llm-rag-security.md#llm-验证方法)（第 7 章）
- [Evidence Pack 字段](#evidence-pack-字段托管-api)（本附录）

**运维与适用范围说明**
- *发布就绪度检查清单面向社区指南维护者 —— 并非 OWASP 提交的强制要求*

## 附录：Cyber AI Profile 映射（NIST IR 8596）

> **用于差距分析的 iprd 指南 —— 并非合规认证或强制性控制措施。** 用于使用 CSF 2.0 语言沟通“安全（Secure）”主题优先级；请勿将各行视为通过/不通过的审计检查清单。

下文展示了从本指南生命周期控制点到 Cyber AI Profile（**Secure** 重点领域）中优先列出的 CSF 2.0 职能（Functions）的示例性桥接映射。叙述性说明详见[第 11 章](11-governance-evidence.md#nist-网络-ai-配置文件csf-映射)。

| 本指南（控制点 / 主题） | CSF 2.0 职能 | Cyber AI Profile 示例结果（Secure） |
|---|---|---|
| 规划、权责归属、AI AUP、策略周期 | Govern（治理） | `GV.OC-04/05`、`GV.PO-02`、`GV.SC-*` |
| 模型、Agent、API、数据集清单 | Identify（识别） | `ID.AM-02/07/08`、`ID.AM-03`（AI 流量分类） |
| 包含对抗性/投毒风险的威胁建模 | Identify（识别） | `ID.RA-01/03/04`；来自学术界越狱研究的网络威胁情报（CTI）（`ID.RA-02`） |
| 访问控制、Agent NHI、最小权限 | Protect（保护） | `PR.AA-01`、`PR.AA-05` |
| 数据完整性 / 投毒 / 泄露防护 | Protect（保护） | `PR.DS-01`、`PR.DS-10` |
| 配置 / 超参数变更控制 | Protect（保护） | `PR.PS-01` |
| CP2–3 / CP7 扫描与验证证据 | Protect / Detect（保护 / 检测） | `PR.PS-04` 日志记录；扫描器输出纳入 Evidence Pack |
| 运行时遥测、制品库/数据集监控 | Detect（检测） | `DE.CM-01/06/09` |
| 发布决策 **CP4 / CP7 / CP8**；事件响应剧本 | Respond / Recover（响应 / 恢复） | `RS.AN-03/07`、模型/数据的备份完整性（`RC.RP`） |
| 完整性检查点 **CP9**（签名/验签或托管配置）；Evidence Pack / AI-BOM（CP9–10） | Govern / Protect（治理 / 保护） | `GV.SC-02` AI SBOM 主题（iprd Secure 优先级 3）；来源追溯见第 5 章 / 第 11 章 |

**防御 / 遏制（Defend / Thwart）：** 用于 SOC 能力规划（AI 辅助检测、AI 赋能的钓鱼与深度伪造防护韧性）——参阅[第 10 章](10-monitoring-soc-ir.md)——不能替代模型流水线上的 Secure 控制措施。

### 参考与来源映射

**框架与标准**
- NIST IR 8596 iprd (2025): Cyber AI Profile. https://doi.org/10.6028/NIST.IR.8596.iprd
- NIST CSF 2.0；NIST AI RMF 1.0

**实施指南（本指南）**
- [第 11 章 —— Cyber AI Profile](11-governance-evidence.md#nist-网络-ai-配置文件csf-映射)
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）

## 附录：ISO/IEC 27090:2026 条款交叉引用

> **指导性标准（非可认证标准）。** 将 [**ISO/IEC 27090:2026**](https://www.iso.org/standard/27090.html)（*网络安全 —— 人工智能（AI）—— 应对 AI 系统的安全威胁与侵害*，ISO/IEC JTC 1/SC 27）作为向 `ISO/IEC 42001` / `ISO/IEC 27001` 风险评估提供输入的主要技术威胁与控制标准；当适用范围重叠时，其优先级高于社区威胁清单。

| ISO/IEC 27090:2026 参考条款 | ISO/IEC 27090:2026 中的主题 | 指南章节与生命周期映射 |
|---|---|---|
| **条款 5（`5.1`）** | 基于风险的 ISO/IEC 27002 控制措施、AI 治理、威胁建模、供应链与红队测试 | [第 2 章](02-scope-risk-threat-model.md) · [第 5 章](05-model-artifact-supply-chain.md) · [第 6 章](06-pipeline.md)（`CP 1–10`） |
| **条款 6.2** | 数据投毒（训练/微调/数据增强） | [第 4 章](04-data-security-privacy.md) · [第 5 章](05-model-artifact-supply-chain.md) · [第 7 章 RAG](07-llm-rag-security.md#检索投毒)（`CP 4`） |
| **条款 6.3** | 逃逸攻击（Evasion attack） | [第 5 章](05-model-artifact-supply-chain.md#最低对抗鲁棒性要求) · [第 12 章 ART](12-threat-control-tools-map.md#l2-经典模型对抗测试art)（`CP 7`） |
| **条款 6.4 与 6.6** | 成员推理（`6.4`）与模型反演（`6.6`） | [第 4 章 隐私](04-data-security-privacy.md#差分隐私) · [第 12 章 隐私审计](12-threat-control-tools-map.md#l2-模型隐私审计) |
| **条款 6.5** | 模型窃取 / 提取 | [第 5 章](05-model-artifact-supply-chain.md#模型窃取与提取路径) · [第 10 章](10-monitoring-soc-ir.md) |
| **条款 6.7** | 直接模型投毒（权重/参数/制品） | [第 5 章](05-model-artifact-supply-chain.md#不安全格式的风险) · [第 6 章](06-pipeline.md#将-cp-8-绑定至-cp-9消除-toctou-间隙)（`CP 2, CP 8↔CP 9`） |
| **条款 6.8** | 敏感模型输出 | [第 4 章](04-data-security-privacy.md) · [第 7 章 KV/输出](07-llm-rag-security.md#kv-cache-安全) · [第 10 章](10-monitoring-soc-ir.md) |
| **条款 6.9 与 6.10** | 提示词注入（`6.9`）与包含注入攻击的输出（`6.10`） | [第 7 章](07-llm-rag-security.md#提示词注入防御从过滤器到架构) · [第 8 章](08-agentic-ai-security.md#工具输出注入) |
| **条款 6.11（`6.11.2–6.11.4`）** | 数据限制、不良行为治理、Agent 最小权限与 AI 来源追溯 | [第 4 章](04-data-security-privacy.md) · [第 5 章 AI-BOM](05-model-artifact-supply-chain.md#sbom-与-ai-bom) · [第 8 章 Intent Gate](08-agentic-ai-security.md#intent-gate) |
| **条款 7（`7.1–7.9`）** | 缓解措施间的相互作用与冲突、生命周期连续性、开发加固、日志记录、限流 | [第 4 章 DP 权衡](04-data-security-privacy.md#差分隐私) · [第 6 章](06-pipeline.md) · [第 10 章](10-monitoring-soc-ir.md) |
| **附录 A、B 与 C** | 生命周期映射（`A`）、传统攻击的 AI 变体（`B`）、联邦/分布式 ML（`C`） | [第 5 章 联邦学习](05-model-artifact-supply-chain.md#联邦学习) · [第 12 章](12-threat-control-tools-map.md) · [第 13 章](13-case-studies.md) |

### 参考与来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：条款 5–7 及附录 A–C（https://www.iso.org/standard/27090.html ）
- OWASP AI Exchange：开源贡献者与实施配套指南（https://owaspai.org/ ）

**实施指南（本指南）**
- [第 1 章 —— 与 ISO/IEC 27090:2026 的关系](01-intro.md#与-isoiec-270902026-的关系) · [第 11 章 —— 治理与 Evidence Pack](11-governance-evidence.md)

## 可追溯性与来源映射规范

本项目清晰区分了**外部标准与研究**及其**自身的原创参考模型、控制架构与可执行产物**。每节末尾的 **`References / Source mapping`** 信息块为工程评审、合规审计和外部引用明确划定了这一边界。

| 类型 | 含义 | 呈现方式 |
|---|---|---|
| **Frameworks and standards（框架与标准）** | 交叉映射到本模型的外部威胁分类体系、法规或标准（`OWASP`、`MITRE ATLAS`、`NIST AI RMF`、`NIST IR 8596`、`ISO/IEC 42001`、`OpenSSF`、`CSA MAESTRO/AARM`、`EU AI Act`） | 附带编号或永久链接引用 |
| **Implementation guidance (this guide)（实施指南（本指南））** | 原创 **MLSecOps 参考模型**核心构件：生命周期控制点（`CP 1–10`）、`CP8↔CP9` 准入绑定、`Evidence Pack` 模式定义、`OPA/Rego` 策略、`Secure-by-Design` 蓝图（`E.7`）以及应急剧本 | 明确界定为本模型的控制架构（而非外部标准正文） |
| **Emerging / research（前沿 / 研究）** | 研究阶段的威胁或缓解方案（例如 `CaMeL`、`FIDES`、`KV-Cloak`、`VReparo`、`SHADE-Arena`） | 论文/预印本引用 + 成熟度说明 |
| **Operational & scope notes（运维与适用范围说明）** | 示例阈值、SLO 校准提示，或非合规认证/非官方背书边界说明 | 在相关处提供简明运维说明 |

### 参考信息块模板

每个主要小节末尾可附加如下格式：

```markdown
### References / Source mapping

**Frameworks and standards**
- OWASP LLM Top 10 (2025): LLM01
- MITRE ATLAS: AML.T0051
- NIST AI RMF: Map / Measure
- ISO/IEC 42001: (relevant clause, when applicable)

**Implementation guidance (this guide)**
- [Lifecycle control points](06-pipeline.md#lifecycle-control-points) (Chapter 6)

**Emerging / research** *(if applicable)*
- Author et al. (year). *Title*. venue/URL — *emerging / not standardized*

**Operational & scope notes** *(if applicable)*
- *Thresholds and tool examples should be calibrated to your threat model and environment.*
```

**推行状态：** 所有章节（第 1–17 章）的主要 `##` 小节均包含每节 `References / Source mapping` 信息块，明确区分外部标准映射与本项目自身的参考模型及产物。下文章节级[参考文献](#参考文献)部分作为主参考书目。

## 参考文献

### 框架与标准

- **ISO/IEC 27090:2026**. *Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*（ISO/IEC JTC 1/SC 27，主要的技术性 AI 网络安全指导标准）。https://www.iso.org/standard/27090.html
- ISO/IEC 42001:2023. *Artificial Intelligence — Management System*.
- ISO/IEC 23894:2023. *Artificial Intelligence — Guidance on Risk Management*.
- OpenSSF (2025). *Visualizing Secure MLOps (MLSecOps) Whitepaper*. https://openssf.org/blog/2025/08/05/visualizing-secure-mlops-mlsecops-a-practical-guide-for-building-robust-ai-ml-pipeline-security/ · PDF: https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf
- NIST (2023). *AI Risk Management Framework (AI RMF 1.0)*. https://www.nist.gov/itl/ai-risk-management-framework
- NIST (2024). *Generative AI Profile (NIST-AI-600-1)*.
- NIST (2025). *Cybersecurity Framework Profile for Artificial Intelligence (Cyber AI Profile)*, NIST IR 8596 iprd (Initial Preliminary Draft). https://doi.org/10.6028/NIST.IR.8596.iprd — https://csrc.nist.gov/pubs/ir/8596/iprd
- NIST (2024). *Transition to Post-Quantum Cryptography Standards*, NIST IR 8547 ipd. https://csrc.nist.gov/pubs/ir/8547/ipd
- NIST. *Cybersecurity Framework (CSF) 2.0*. https://www.nist.gov/cyberframework
- European Union (2024). *EU AI Act*. https://artificialintelligenceact.eu/
- Cloud Security Alliance (2025). *MAESTRO — Multi-Agent Environment Security Framework*.
- Cloud Security Alliance. *AARM — Autonomous Action Runtime Management*. https://aarm.dev/

### 威胁分类与安全指南

- OWASP (2024–2025). *AI Exchange* —— 全面的 AI 安全与隐私框架。https://owaspai.org/
- OWASP (2025). *Top 10 for LLM Applications (2025)*. https://owasp.org/www-project-top-10-for-large-language-model-applications/
- OWASP. *Top 10 for Agentic Applications* / *Agentic Security Initiative*.
- OWASP. *Machine Learning Security Top 10*（`draft` 状态）。
- OWASP. *Machine Learning Security Verification Standard (MLSVS)*（孵化项目： https://github.com/OWASP/www-project-mlsecops-verification-standard ）、*LLM Verification Standard (LLMSVS)*（ https://github.com/OWASP/www-project-llm-verification-standard ）与 *AI Security Verification Standard (AISVS)*（`v1.01`、`1.02-dev` 及 `Appendix C: AI for Code Generation`： https://github.com/OWASP/AISVS ）。
- OWASP. *Non-Human Identities Top 10 (2025)*. https://owasp.org/projects/non-human-identities-top-10
- OWASP. *MCP Top 10* (2025). https://owasp.org/www-project-mcp-top-10/
- OWASP Cheat Sheet Series. *MCP Security*. https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
- Hou et al. (2025). *Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions*. arXiv:2503.23278
- Radosevich, B. & Halloran, J. T. (2025). *MCP Safety Audit: LLMs with the Model Context Protocol Allow Major Security Exploits*. arXiv:2504.03767
- Narajala, V. S. & Habler, I. (2025). *Enterprise-Grade Security for the Model Context Protocol (MCP): Frameworks and Mitigation Strategies*. arXiv:2504.08623
- e2b-dev. *awesome-mcp-gateways*. https://github.com/e2b-dev/awesome-mcp-gateways
- AIM-Intelligence. *awesome-mcp-security*. https://github.com/AIM-Intelligence/awesome-mcp-security
- Puliczek. *awesome-mcp-security*（社区维护）。https://github.com/Puliczek/awesome-mcp-security
- SlowMist. *MCP Security Checklist*. https://github.com/slowmist/MCP-Security-Checklist
- razashariff. *mcps-audit*（新兴社区扫描器）。https://github.com/razashariff/mcps-audit —— 相关 IETF 个人草案：https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/
- invariantlabs-ai. *mcp-scan* (Snyk Agent Scan). https://github.com/invariantlabs-ai/mcp-scan
- riseandignite. *MCP-Shield*. https://github.com/riseandignite/mcp-shield
- eqtylab. *MCP Guardian*. https://github.com/eqtylab/mcp-guardian
- StacklokLabs. *ToolHive*. https://github.com/StacklokLabs/toolhive
- harishsg993010. *Damn Vulnerable MCP Server*. https://github.com/harishsg993010/damn-vulnerable-MCP-server
- MITRE. *ATLAS — Adversarial Threat Landscape for AI Systems*. https://atlas.mitre.org/
- *AI Vulnerability Database (AVID)*. https://avidml.org/
- *AI Incident Database*. https://incidentdatabase.ai/

### 开源工具与项目

- `Adversarial Robustness Toolbox (ART)` —— 经典模型对抗测试工具箱
- `Microsoft PyRIT` —— 多阶段 LLM 红队测试框架
- `ModelScan` (Protect AI) —— 模型制品扫描器
- `Garak` (NVIDIA) —— LLM 漏洞扫描器
- `Vigil`、`Promptfoo`、`Giskard` —— LLM/RAG 测试与红队评估工具
- `NeMo Guardrails`（护栏引擎）、Meta `Llama Guard`（内容审核模型，常作为 NeMo 护栏组件）、Guardrails Hub `LlamaGuard7B`（可选 L0 层 —— 不能替代 NeMo）、`Lakera Guard`、`Patronus AI` —— L6 运行时防护；不仅限于 CI 阶段

- `lintML` (NVIDIA)、`NB Defense` (Protect AI) —— 代码规范检查器与 Notebook/ML 代码扫描器
- `Gitleaks`、`Trivy`、`Syft`、`Grype` —— 密钥扫描 / SCA / SBOM 工具
- `Checkov`、`tfsec`、`OPA`/`Conftest`、`Kyverno` —— IaC 与策略即代码（Policy-as-Code）
- `Sigstore / Cosign / Rekor`、`sigstore/model-transparency`（`model-signing`）、`SLSA`、`in-toto Attestation Framework v1` / `DSSE`（https://github.com/in-toto/attestation ）、`in-toto/witness`（https://github.com/in-toto/witness ）、`in-toto/archivista`（https://github.com/in-toto/archivista ） —— 模型签名、DSSE 步骤证明集合以及私有图谱来源存储
- `CycloneDX 1.7 (ECMA-424)`、`cdxgen`（`aibom`）、`OWASP AIBOM Generator`、`aisbom-cli`（https://github.com/Lab700xOrg/aisbom ） —— SBOM 与 ML-BOM/AI-BOM
- `Docker Model Runner`（https://docs.docker.com/ai/model-runner/ ） —— 基于 OCI 打包的本地模型运行器（开发/CI）
- `agentgateway`（https://github.com/agentgateway/agentgateway ）、`mcp-firewall`（https://github.com/ressl/mcp-firewall ）、`ToTra`（https://github.com/SugaC-275/ToTra ）、`ThinkWatch`（https://github.com/ThinkWatchProject/ThinkWatch ） —— AI/MCP 网关与代理
- `B-AVIBench` / `AVIBench`（https://github.com/zhanghao5201/B-AVIBench ）、`CircleGuardBench`（https://github.com/whitecircle/circle-guard-bench ） —— 多模态与护栏评估基准
- `AI-exploits` (Protect AI)、`AI-Infra-Guard` (Tencent)、`Agentic Security`、`PurpleLlama` (Meta)、`Mindgard CLI` —— MLOps 基础设施与 Agent 测试工具
- `PrivacyRaven` (Trail of Bits)、`ML Privacy Meter`、`TensorFlow Privacy`、`OpenDP` —— 隐私审计与差分隐私工具
- `huntr.com` —— 专注于 AI/ML 的漏洞赏金平台
- `awesome-MLSecOps`、`Awesome-LM-SSP`、`awesome-llm-security`、`awesome-llm-supply-chain-security` —— MLSecOps 参考资源清单

### 参考论文与报告

- Wallace, E. et al. (2024). *The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*. arXiv:2404.13208. https://arxiv.org/abs/2404.13208
- Hines, K. et al. (2024). *Defending Against Indirect Prompt Injection Attacks With Spotlighting*. arXiv:2403.14720. https://arxiv.org/abs/2403.14720
- Willison, S. (2023). *The Dual LLM pattern for building AI assistants that can resist prompt injection*. https://simonwillison.net/2023/Apr/25/dual-llm-pattern/
- Debenedetti, E. et al. (2025). *Defeating Prompt Injections by Design* (CaMeL). arXiv:2503.18813. https://arxiv.org/abs/2503.18813
- Beurer-Kellner, L. et al. (2025). *Design Patterns for Securing LLM Agents against Prompt Injections*. arXiv:2506.08837. https://arxiv.org/abs/2506.08837
- Costa, M. et al. (2025). *Securing AI Agents with Information-Flow Control* (FIDES). arXiv:2505.23643. https://arxiv.org/abs/2505.23643
- Debenedetti, E. et al. (2024). *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*. arXiv:2406.13352. https://arxiv.org/abs/2406.13352
- Luo, Z. et al. (2026). *Shadow in the Cache: Unveiling and Mitigating Privacy Risks of KV-cache in LLM Inference* (KV-Cloak). NDSS 2026. https://arxiv.org/abs/2508.09442
- Wu, G. et al. (2025). *I Know What You Asked: Prompt Leakage via KV-Cache Sharing in Multi-Tenant LLM Serving* (PromptPeek). NDSS 2025. https://doi.org/10.14722/ndss.2025.241772
- *To Cache or Not to Cache: Understanding and Mitigating Safety Incompatibility in Cross-Model KV Cache Reuse* (VReparo, 2026). https://arxiv.org/abs/2610.15721
- Chan, B.J. et al. (2024). *Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks* (`CAG`). https://arxiv.org/abs/2412.15605
- Meeus, M. et al. (2025). *The Canary's Echo: Auditing Privacy Risks of LLM-Generated Synthetic Text* (ICML 2025). https://arxiv.org/abs/2502.14921
- *SHADE-Arena: Evaluating Subtle Sabotage and Monitoring Evasion in LLM Agents* (2025). https://arxiv.org/abs/2506.15740
- Zhang, H. et al. (2024). *B-AVIBench: Evaluating Robustness of LVLMs on Black-box Adversarial Visual-Instructions*. https://arxiv.org/abs/2403.09346
- Sharif, R. *MCPS: Cryptographic Security Layer for the Model Context Protocol* (IETF individual Internet-Draft). https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/
- Shumailov, I. et al. (2023). *The Curse of Recursion: Training on Generated Data Makes Models Forget* (Model Collapse).
- Greshake, K. et al. (2023). *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*.
- Zou, W. et al. (2024). *PoisonedRAG: Knowledge Poisoning Attacks to RAG*.
- Goodfellow, I. et al. (2015). *Explaining and Harnessing Adversarial Examples* (FGSM).
- Carlini, N. & Wagner, D. (2017). *Towards Evaluating the Robustness of Neural Networks*.
- Trail of Bits (2024). *LeftoverLocals (CVE-2023-4969)*. https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/
- HiddenLayer. *SILENT SABOTAGE* —— 滥用 Pickle 转 SafeTensors 转换机器人的攻击研究。https://hiddenlayer.com/research/silent-sabotage/
- HiddenLayer (2024). *NOT SO CLEAR: How MLOps Solutions Can Muddy the Waters of Your Supply Chain* (ClearML). https://www.hiddenlayer.com/innovation-hub （安全公告：https://nvd.nist.gov/vuln/detail/CVE-2024-24590 ）
- Mithril Security (2023). *PoisonGPT*. https://blog.mithrilsecurity.io/ · https://github.com/mithril-security
- Röttger, P. et al. (2024). *Safety-Tuned LLMs Are Not Safer*（过度拒绝与安全性权衡）。
- Sigstore Blog (2025). *Practical Model Signing with Sigstore — model-transparency v1.0*.
- Cohen, S. et al. (2024). *Here Comes the AI Worm (Morris II): Zero-click Worms Targeting GenAI-Powered Applications*.
- Spracklen, J. et al. (2024). *We Have a Package for You: Package Hallucinations by Code-Generating LLMs (Slopsquatting)*.
- ZJU-SEC. *TensorAbuse — Transforming AI Models into Malware by Abusing TensorFlow APIs*.
- Li, Y. et al. (2024). *BadEdit: Backdooring Large Language Models by Model Editing*.
- Xiang, Z. et al. (2024). *BadChain: Backdoor Chain-of-Thought Prompting for LLMs*.
- Morris, J. X. et al. (2023). *Text Embeddings Reveal (Almost) As Much As Text* (Embedding Inversion).
- Rando, J. & Tramèr, F. (2024). *Universal Jailbreak Backdoors from Poisoned Human Feedback*.

> 关于 AISecOps 的说明：术语 `AISecOps`（例如 NSFOCUS (2023)《*AISecOps Whitepaper*》）指的是“在安全运营/SOC 中使用 AI”，与本指南所属领域不同；仅在第 1 章中引用该来源以作概念区分。

## 附录：论断与证据

本附录将本指南中的关键论断映射至可验证的参考来源：

| 主题 / 论断 | 建议参考来源 |
|---|---|
| `Model Collapse`（模型崩溃） | Shumailov et al., *The Curse of Recursion* (2023) |
| `Indirect / Tool-mediated Injection`（间接 / 工具介导注入） | Greshake et al., *Not what you've signed up for* (2023) |
| `RAG / Retrieval Poisoning`（RAG / 检索投毒） | Zou et al., *PoisonedRAG* (2024); `OWASP LLM04`（RAG 语料投毒） |
| `Adversarial Evasion`（对抗逃逸） | Goodfellow et al. (2015); Carlini & Wagner (2017); `MITRE ATLAS AML.T0015` |
| `Overrefusal`（过度拒绝） | Röttger et al., *Safety-Tuned LLMs Are Not Safer* (2024)；运维阈值调优（非 OWASP Top 10 类别） |
| `Agentic Threats` / `Tool Misuse`（智能体威胁 / 工具滥用） | `OWASP Top 10 for Agentic Applications`; CSA `MAESTRO` |
| `System Prompt Leakage` / `LLM07`（系统提示词泄露） | `OWASP Top 10 for LLM Applications (2025)` |
| `Vector & Embedding Weaknesses` / `LLM08`（向量与嵌入薄弱环节） | `OWASP Top 10 for LLM Applications (2025)` |
| `LeftoverLocals`（GPU 显存泄露） | Trail of Bits, `CVE-2023-4969` (2024); https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/ |
| 不安全的 HuggingFace 模型（Pickle RCE） | ReversingLabs / Protect AI `ModelScan` (2025); https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face |
| `AI Worm / Zero-click`（AI 蠕虫 / 零点击攻击） | Cohen et al., *Here Comes the AI Worm (Morris II)* (2024) |
| `Models-as-Malware`（模型即恶意软件） | ZJU-SEC, *TensorAbuse* |
| `Package Hallucination`（软件包幻觉） | Spracklen et al., *We Have a Package for You* (2024) |
| `Embedding Inversion`（嵌入向量反演） | Morris et al., *Text Embeddings Reveal (Almost) As Much As Text* (2023) |
| 合成文本泄露（`The Canary's Echo`） | Meeus et al. (ICML 2025); https://arxiv.org/abs/2502.14921 |
| 跨模型 KV 复用（`VReparo`） | https://arxiv.org/abs/2610.15721 （前沿研究） |
| `Advanced Backdoors (RLHF/CoT/Edit)`（高级后门） | Rando & Tramèr (2024), Xiang et al. (2024), Li et al. (2024) |
| `SILENT SABOTAGE / ClearML` | HiddenLayer Research; https://hiddenlayer.com/research/silent-sabotage/ ; https://www.hiddenlayer.com/innovation-hub (CVE-2024-24590) |
| `PoisonGPT` 供应链演示 | Mithril Security, *PoisonGPT* (2023); https://blog.mithrilsecurity.io/ · https://github.com/mithril-security |
| Agent API 密钥暴露模式 | 设计反模式（示例性）；见第 13 章 |
| 9 阶段 MLOps 生命周期与控制主题 | OpenSSF *Visualizing Secure MLOps* Whitepaper (2025) |
| Shadow AI（三星模式） | 第 13 章案例研究；第 11 章中的 CTAIO / Proofpoint Shadow AI 参考资料 |
| MCP 安全实验 | 第 13 章 MCP 红队实验；OWASP MCP Top 10 (2025); `mcps-audit`、Agent Scan |
| BentoML / LangChain 反序列化 RCE | CVE-2025-27520 (BentoML, GHSA-33xw-247w-6hmc); CVE-2025-68664 (LangChain core, GHSA-c67j-w6g6-q2cm) |
| Kubernetes MLSecOps 基线 | 第 16 章（模式与上游参考；集群清单文件不保存在仓库内） |

### 参考与来源映射

**框架与标准**
- 本章[参考文献](#参考文献)中引用的一手来源；表内各行中的 CVE/NVD 与厂商研究 URL

**实施指南（本指南）**
- 事件标签详见[案例研究](13-case-studies.md)（第 13 章）；各章论断分别映射至第 5–11 章中的生命周期控制措施

## Mermaid 图表指南

`chapters-en/` 中的图表同时提供 **Mermaid 源码**（可编辑）与 **PNG**（用于 GitHub / Word / PDF 回退显示）。权威 Mermaid 源文件也存放在 `assets/diagrams/source/*.mmd`。

- **GitHub / MkDocs：** 当渲染器支持时，Mermaid 代码块会直接渲染；同时每张图表下方保留 PNG，以确保显示可靠性。
- **附录 E 示例 A–D（`_10`–`_21`）：** 采用 SVG 优先的手工绘制图表；仅提供 PNG —— 无 Mermaid 源码。
- **重新生成 PNG：** 编辑 `assets/diagrams/source/*.mmd`，然后运行 `python scripts/build-docx.py --render-mermaid`。

GitHub 内置的 Mermaid 渲染器在部分复杂的 `flowchart LR` 图表上仍可能渲染失败；请保留 PNG 图片行作为可靠的展示兜底。

### 参考与来源映射

**实施指南（本指南）**
- 图表资产：`assets/diagrams/`；Mermaid 源码：`assets/diagrams/source/*.mmd`

**运维与适用范围说明**
- *采用 PNG 优先的发布方式是维护者工作流的工程决策 —— 并非安全标准*

## GitHub 版本

**当前版本：** v2.0.0（2026-11-27）。参阅 [CHANGELOG.md](../i18n/zh/CHANGELOG.md) 与 [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.0)。

本指南以 Markdown 格式维护于 [MLSecOps 仓库](https://github.com/MHaghighian/MLSecOps)。技术术语在适当之处采用 `inline code`（行内代码）格式，以便快速浏览检索。

### 参考与来源映射

**实施指南（本指南）**
- [GitHub 版本](#github-版本)（本节）；发布元数据见仓库 README 与 `CHANGELOG.md`

## 最终结语

AI 安全无法通过单一工具、一条安全提示词或一次简单测试来解决。唯有将数据、模型、供应链、生命周期决策、运行时以及安全运营视为一个统一且可审计的整体流程，AI 系统的安全性才具备可辩护性。

### 本指南的贡献

除交叉映射 **ISO/IEC 27090:2026**、ISO/IEC 42001、OpenSSF、NIST、CSA 与 OWASP 框架外，本项目还在指南正文、`schemas/`、`policies/` 与附录 E 中构建了一套独立的 **MLSecOps 参考模型与控制架构**：

1. **十个生命周期控制点（`CP 1–10`）：** 覆盖从变更发起至持续监控和 SOC 的全流程。
2. **明确分离：** 将证据生成步骤与**阻断式发布决策**（`CP 4、7、8`；`CP 7` 在成熟度 2 级及以上为阻断式）以及绑定至已批准 CP 8 摘要的强约束 **CP 9 完整性/准入检查点**清晰区分。
3. **机器可读的 `Evidence Pack`**（[`schemas/`](../schemas/zh/README.md)）：完整封装于 `in-toto` v1 证明信封（[`schemas/mlsecops-attestation.v1.schema.json`](../schemas/mlsecops-attestation.v1.schema.json)）中，并配套可执行的 **OPA/Conftest 准入控制示例**（[`policies/`](../policies/zh/README.md)）。
4. **`Secure-by-Design` 蓝图**（[附录 E.7](17-appendix-e-implementation-reference.md#e7-安全设计实践示例)）与分布式集群参考卡（`E.1.8`），端到端打通威胁建模、运行时遏制、SOC 与治理体系。
5. **可执行的一致性规范与受控评估：** 形式化的 `MLS-*` 一致性配置（1–3 级），配套条款级 `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`、`CSA MAESTRO` 七层模型、`MITRE ATLAS`、`ISO/IEC 42001` 与 `NIST AI RMF` 桥接映射表（[`references/STANDARDS-ALIGNMENT.md`](../references/zh/STANDARDS-ALIGNMENT.md)）以及可复现的受控基准测试（[`references/EVALUATION-BENCHMARK.md`](../references/zh/EVALUATION-BENCHMARK.md)）。

计划在生产环境中落地的团队应结合使用[附录 E：实施参考](17-appendix-e-implementation-reference.md)（架构卡、决策矩阵、模板、应急剧本、主控制矩阵及完整实战架构示例）。

通过将 `Risk Management` 与 `Threat Modeling`、生命周期控制点、可量化安全保障、运行时控制措施以及 `Evidence Pack` 清晰解耦与协同，组织能够在具备安全保障与可审计辩护力的前提下将模型部署至生产环境。

采用本参考模型所载实践的组织，能够提升生产环境中 AI 部署的**可审计性与可辩护性**。本指南是对外部标准（OpenSSF、OWASP、NIST、ISO 及法律顾问意见）的补充，不构成合规监管认证或法律意见的替代。

### 参考与来源映射

**框架与标准**
- **ISO/IEC 27090:2026**（主要的 AI 网络安全标准 —— 条款 5–7 及附录 A–C）
- ISO/IEC 42001
- OpenSSF MLSecOps 白皮书（2025）
- NIST AI RMF
- OWASP LLM Top 10 (2025) 与 OWASP AI Exchange

**实施指南（本指南）**
- [本指南的贡献](#本指南的贡献)（本节）
- [附录 E：实施参考](17-appendix-e-implementation-reference.md)（第 17 章）
- [`schemas/`](../schemas/zh/README.md) · [`policies/`](../policies/zh/README.md)
