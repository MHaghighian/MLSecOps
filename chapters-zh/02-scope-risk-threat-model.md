# 第 2 章：范围、受众与威胁模型

## 本文适用范围

本文面向在生产运营环境中开发、部署或维护 `ML` 或 `AI` 系统的组织。这些系统涵盖从传统的表格模型和计算机视觉模型，到 `LLM`、`RAG` 架构、多租户服务以及智能体（Intelligent Agents）等各类形态。

`MLSecOps` 并非适用于所有组织的“一刀切”方案。安全控制措施必须依据架构形态、数据敏感性、模型类型、模型访问级别、用户类型、合规要求以及潜在威胁来选择。

### 参考与来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 5 章（组织背景）、第 6 章（AI 特有损害类型）、附录 A（生命周期映射）
- NIST AI RMF：Govern / Map（治理与映射：背景和范围）
- ISO/IEC 42001：AI 管理体系的范围

**实施指南（本指南）**
- [涵盖的场景](#涵盖的场景)
- [基于威胁模型选择控制措施](#基于威胁模型选择控制措施)

## 涵盖的场景

本文的适用范围可以通过若干具体场景来更清晰地说明。这些场景表明，每种系统的攻击面各不相同：

| 场景 | 安全关注重点 |
|---|---|
| 传统 `ML` 模型 | 数据完整性、`Artifact` 安全、`Adversarial` 攻击以及训练和部署流水线的保护 |
| `LLM` 与 `RAG` 系统 | `Runtime` 风险，例如 `Prompt Injection`、`Retrieval Poisoning`、数据泄露以及不安全输出 |
| 托管 AI 服务（Managed AI services） | Azure OpenAI、Amazon Bedrock、Vertex AI 或类似 API 的责任共担；客户端控制措施，例如网关、数据边界、密钥管理、日志记录和 RAG 授权 |
| `Agentic AI` | 工具、记忆、自动化工作流、智能体间通信，以及 `Tool Misuse`/`Tool Abuse`（`ASI02`）和权限提升等风险 — 参见[第 8 章参考架构与六域模型](08-agentic-ai-security.md#智能体参考架构) |
| `MCP` 工具服务器与 IDE 智能体 | 工具投毒（Tool poisoning）、影子 MCP（`MCP09`）、Schema 撤梯攻击（schema rug-pull）、令牌暴露 — 参见[第 7 章 — MCP 安全](07-llm-rag-security.md#模型上下文协议mcp安全) |
| 影子 AI（Shadow AI，未经批准的 LLM 使用） | 通过面向消费者的 ChatGPT/Copilot、个人 API 密钥、未受治理的浏览器扩展发生的数据外泄 — 参见[第 11 章 — 影子 AI 治理](11-governance-evidence.md#影子-ai-治理) |
| 企业级与多租户架构 | 租户隔离、访问控制、网络分段、推理隔离和数据治理 — Kubernetes 模式参见[第 16 章](16-kubernetes-deployment-reference.md) |
| `Edge / IoT / TinyML` | 资源受限、物理设备安全、安全模型更新（`OTA`）以及端侧模型保护 |
| 信息物理系统（`CPS/ICS`） | 安全性（Safety）影响、针对传感器的对抗攻击以及工业控制中的决策完整性 |

对于 `Edge`、`IoT` 和 `CPS` 系统，除了本指南中的控制措施外，还必须使用专门的框架单独评估物理风险、安全性（Safety）和资源限制；这些场景**不在本版本控制集的覆盖范围内**，此处列出仅作完整性说明。本指南主要聚焦于云原生与企业级架构。

> **风险范围：** 本指南管理的是**信息安全风险（Security risk）**。**安全性（Safety，即对人员、财产或环境造成伤害的风险）**是 ISO/IEC 23894 下的一级 AI 风险源，本指南将其**移交外部专门处理（defers）**而非直接覆盖——这并非因为它不重要。请结合本指南的安全控制措施，通过 ISO/IEC 23894 和 ISO/IEC 42001 评估安全性（Safety）、公平性以及社会/基本权利风险。

**v1.5.0 范围之外的内容：** 非英语本地化版本；行业法规的完整法律解释；超大规模云厂商定制硅片硬件制造及完整的硬件 TEE/机密 GPU（confidential-GPU）部署架构（仅包含第 5 章/`schemas/` 中的高层认证挂钩、`E.1.8` 中的集群控制以及第 16 章中的 CVM 存储说明；请参见供应商文档）；详尽的影子 AI 或 MCP 产品目录。**影子 AI 治理**（第 11 章）、**MCP 安全**（第 7 章）、**分布式预训练 / RLHF-DPO**（`E.1.8`）以及 **Kubernetes 部署参考**（第 16 章）作为可落地的运营模式包含在本指南范围内——而非作为供应商调研。案例研究参见：[第 13 章](13-case-studies.md)。

本指南并非所有主题都对每个团队具有同等的强制性。例如，数值型的 `Adversarial Robustness` 测试对于 `Tabular` 或 `Vision` 模型非常重要，但对于不含专有数据的 `Pure LLM API`，其中部分工作的适用性就较为有限。

### 参考与来源映射

**框架与标准**
- OWASP AI Exchange：[威胁概览（threats overview）](https://owaspai.org/go/threatsoverview/) - 威胁适用性因 AI 类型而异
- OWASP LLM Top 10 (2025)
- OWASP Agentic (`ASI02`)
- OWASP MCP Top 10 (`MCP09`) - 对应上方场景表中的相关条目

**实施指南（本指南）**
- [攻击面矩阵](#攻击面矩阵)
- [第 8 章](08-agentic-ai-security.md)、[第 11 章 影子 AI](11-governance-evidence.md#影子-ai-治理)、[第 16 章](16-kubernetes-deployment-reference.md)

### 托管 AI 服务范围

许多组织通过托管服务消费 AI 能力，而非自行训练和托管模型权重。在这些情况下，组织通常无法对服务提供商的基础模型权重进行签名或扫描。MLSecOps 依然适用，但证据形态会发生变化：

| 提供商管理区域 | 客户管理区域 |
|---|---|
| 基础模型权重、提供商训练基础设施、提供商侧模型补丁 | 提示词与系统指令设计、RAG 数据源、租户授权、网关策略、日志记录、DLP、密钥管理、事件响应、供应商配置审查 |
| 提供商内容安全功能及平台日志（如可用） | 验证提供商控制措施是否已启用、配置妥当、受监控，并已纳入组织的证据记录中 |

对于托管 AI API，组织应在威胁模型中记录责任共担边界。当无法进行模型签名或制品（Artifact）扫描时，应收集替代性证据，例如：已批准的模型/服务标识符、区域（Region）、租户、API 版本、配置快照、访问策略、网关控制措施、红队测试结果以及运行时遥测数据。

## 托管 AI 服务安全参考

使用 Azure OpenAI、Amazon Bedrock、Google Vertex AI 或类似 API 的组织很少直接控制基础模型权重。在责任共担边界的**客户侧**，MLSecOps 依然适用。当[第 6 章](06-pipeline.md)的控制点 5–9 指代“配置（configure）”或“完整性证据（integrity evidence）”而非训练/签名时，请参考本节。

### 客户控制栈

| 层级 | 控制内容 | 生命周期控制点 | 指南参考 |
|---|---|---|---|
| 身份与访问 | API 密钥、OAuth、RBAC、租户隔离 | 1, 3, 8 | [第 5 章 密钥管理](05-model-artifact-supply-chain.md)、[第 16 章](16-kubernetes-deployment-reference.md) |
| 数据边界 | 允许进入提示词/RAG 的内容；入口/出口 DLP | 4, 7, 10 | [第 4 章](04-data-security-privacy.md)、[第 7 章 网关](07-llm-rag-security.md) |
| 配置 | 已批准的模型/部署 ID、区域、API 版本、安全设置 | 5, 8, 9 | [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack) |
| 托管 API 上的 RAG | 数据摄入 ACL、检索授权、源变更时重新建立索引 | 4, 5, 7 | [第 7 章 RAG](07-llm-rag-security.md#rag-安全架构) |
| 运行时 | 网关、护栏（Guardrails）、日志记录、速率限制 | 10 | [第 7 章](07-llm-rag-security.md)、[第 10 章 SOC](10-monitoring-soc-ir.md) |
| 基于托管模型的智能体 | 作用域受限的工具、Intent Gate、MCP 白名单 | 7, 10 | [第 8 章](08-agentic-ai-security.md) |

### 无法签名模型权重时的替代证据

| 替代对象… | 记录内容… |
|---|---|
| 模型权重哈希 + 签名 | 已批准的提供商、模型/部署名称、区域、API 版本、配置快照 |
| 训练数据血缘 | RAG 数据源清单、摄入审批记录、索引版本 |
| 权重后门扫描 | 提示词注入测试集、RAG 泄露测试、输出策略测试（[第 7 章 验证方法](07-llm-rag-security.md#llm-验证方法)） |
| 仓库晋升（Registry promotion） | 在 **CP 4、7、8** 记录的**发布决策**（Level 2+ 时 CP 7 为阻断型）；另在存储/部署前于 **CP 9 设置完整性检查点** |

### 托管 AI 的最低基线

1. 在提供商 API 前置企业级网关或代理（应用中禁止硬编码或直接使用原始密钥）。
2. 在提示词入口与响应出口实施 DLP。
3. 实施 RAG 数据摄入白名单及检索时的 ACL 控制。
4. 将运行时日志接入 SIEM 并设置保留策略。
5. 在威胁模型和 `Evidence Pack` 中记录责任共担声明。

扩展检查清单：[附录 D — 托管 AI 服务](15-conclusion-appendix.md#附录-d托管-ai-服务安全参考)。

当模型通过本地 OpenAI 兼容栈在**开发者笔记本电脑或 CI 运行器（CI runner）**上运行时（例如使用包含 OCI 打包权重的 Docker Model Runner），请使用架构卡 [E.1.7](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner) — 而非托管 API 或 Kubernetes 架构卡。请在威胁模型中对该路径进行盘点（端点暴露、镜像仓库信任、未认证的本地 API）。

### 参考与来源映射

**框架与标准**
- 云提供商责任共担模型（Azure OpenAI、Amazon Bedrock、Google Vertex AI — 供应商文档）
- ISO/IEC 42001：供应商与第三方 AI 服务主题

**实施指南（本指南）**
- [附录 D - 托管 AI 服务](15-conclusion-appendix.md#附录-d托管-ai-服务安全参考)（第 15 章）
- [配置模式下的生命周期控制点 5-9](06-pipeline.md#生命周期控制点)（第 6 章）

**运营与范围说明**
- *客户控制栈和证据替代对照表定义了面向托管 API 消费方的运营模式，而非提供商强制要求。*

## 主要受众

| 受众 | 主要需求 |
|---|---|
| `ML` 与 `MLOps` 团队 | 构建安全流水线、模型测试以及 `Artifact` 控制 |
| 安全团队 | 威胁建模、定义生命周期发布决策标准以及监控 AI 攻击 |
| 平台团队 | 基础设施隔离、访问控制以及与 `CI/CD` 的安全集成 |
| 治理与风险团队 | 记录证据、框架合规以及风险管理 |
| 产品团队 | 理解系统局限性、用户风险以及安全发布要求 |

### 参考与来源映射

**实施指南（本指南）**
- [如何使用本指南](01-intro.md#如何使用本指南)（第 1 章）
- [阅读路径](TABLE-OF-CONTENTS.md#阅读路径)

## 基于威胁模型选择控制措施

并非所有系统都需要所有控制措施。只有当实际使用联邦学习时，`Federated Learning` 安全才至关重要。只有当智能体能够调用真实的敏感工具时，针对 `Multi-Agent` 系统的复杂控制措施才有意义。`Transparency Log` 和高级 `Attestation` 链条在具有严格审计和可抗辩供应链要求的组织中更具价值。

在许多项目中，少量简单但正确落实的控制措施远胜于庞大而残缺的架构：

- 数据与 `Artifact` 扫描
- 模型签名与 `Provenance` 记录
- 发布决策强制执行
- `Runtime` 访问控制
- 在 `Evidence Pack` 中记录证据

`MLSecOps` 的目标不是堆砌更多工具；其目标是选择与架构、风险以及团队运营能力相匹配的控制措施。

### 参考与来源映射

**框架与标准**
- OWASP AI Exchange：[风险分析（risk analysis）](https://owaspai.org/go/riskanalysis/) - 控制措施的选择遵循威胁适用性
- NIST AI RMF：Map（上下文驱动的风险优先级排序）

**运营与范围说明**
- *始终如一地强制执行一小组核心控制措施，优于复杂但部分落地的工具链。*

## AI 系统资产清单

在开展威胁建模或应用生命周期控制之前，组织必须清楚**存在哪些 AI 系统**。维护一份统一的清单，同时覆盖**已批准的（sanctioned）**生产系统（属于第 6 章范围）和**影子（shadow）**工具（[第 11 章](11-governance-evidence.md#影子-ai-治理)中的并行轨道）。

| 字段 | 已批准系统 | 影子 / 未经批准的工具 |
|---|---|---|
| 名称 / ID | 服务或产品标识符 | 工具名称（如消费级 ChatGPT、IDE MCP） |
| 架构 | 传统 ML、LLM、RAG、智能体、托管 API | 浏览器、桌面端、个人 API 密钥 |
| 数据敏感性 | 处理的最高密级分类 | 若粘贴生产数据产生的风险 |
| 所有者 | 工程 + 安全联系人 | 发现来源（CASB、问卷调查） |
| 生命周期路径 | MLSecOps 控制点 1–10 | AI-AUP、网关、阻止/允许策略 |
| 威胁模型参考 | 版本化文档 + `Evidence Pack` | 已记录的风险接受或整改措施 |

在控制点 1（`Initiate Change`）记录资产清单，并在引入新服务、RAG 数据源、智能体或 MCP 服务器时及时刷新。影子 AI 的发现步骤保留在第 11 章；本清单将已批准条目与影子条目**关联起来**，使治理团队和 MLSecOps 团队共享同一视图。

### 参考与来源映射

**框架与标准**
- [AI 计划 / 资产清单（AI program / inventory）](https://owaspai.org/go/aiprogram/)
- [如何组织 AI 安全（GUARD）](https://owaspai.org/go/organize/)

**实施指南（本指南）**
- [生命周期控制点 1](06-pipeline.md#生命周期控制点)（第 6 章）
- [影子 AI 治理](11-governance-evidence.md#影子-ai-治理)（第 11 章）
- [威胁模型模板](17-appendix-e-implementation-reference.md#e3-威胁模型模板)（附录 E.3）

## 风险管理

风险管理决定了哪些资产对组织最为重要、可接受的风险水平是多少，以及必须满足哪些法律或组织要求。`NIST AI RMF`、`ISO/IEC 42001`、`ISO/IEC 23894` 以及 `EU AI Act` 等框架即应用于这一层面。

威胁建模是更偏技术性的层面。在这一阶段，需要确定攻击者如何接近系统、哪些组件位于攻击面上，以及必须在数据、流水线、模型、`Runtime` 或基础设施上应用哪些控制措施。

在这一层面，通常会使用 `OWASP ML Top 10`、`OWASP LLM Top 10`、`OWASP MCP Top 10`、`MITRE ATLAS` 等资源以及 `STRIDE` 等方法，以便用统一的技术和运营语言来描述威胁。当架构中涉及 **影子 AI**、**MCP 服务器**和 **Kubernetes 推理**时，请将[攻击面矩阵](#攻击面矩阵)中的相应行纳入考量。

### MLSecOps 风险分析工作流

请在 [AI 系统资产清单](#ai-系统资产清单) 更新就绪后使用此运营工作流。它将治理层面的风险管理与生命周期发布决策连接起来——但不能替代组织级的风险登记册或法务审查。

| 步骤 | 行动 | 面向 MLSecOps 的产出 |
|---|---|---|
| 1. 界定范围 | 确认架构、数据分级、托管还是自建、智能体/MCP | 资产清单条目 + 攻击面矩阵条目 |
| 2. 识别威胁 | 将资产映射至威胁（Exchange 决策树、OWASP Top 10、ATLAS） | 每个组件的威胁列表 |
| 3. 选择控制措施 | 选择强制性控制措施；映射至控制点 2–10 | 威胁模型中的控制矩阵 |
| 4. 评估风险 | 针对每个威胁评估可能性 × 影响；注明供应商与客户责任 | 剩余风险登记册 |
| 5. 定义阻断条件 | 在 **CP 4、7、8** 设置**发布**阻断条件（Level 2+ 时 CP 7 为阻断型）；另在 **CP 9** 设置强制性**完整性检查点**；定义测试阈值 | 版本化的威胁模型 |
| 6. 记录证据 | 为每项控制措施指定 `Evidence Pack` 字段 | 附录 E.4 中的模板 |
| 7. 持续监控 | 当架构变更、持续训练（CT）、索引更新或发生事件时重新评估 | 更新后的威胁模型版本 |

在威胁识别阶段，[OWASP AI Exchange 威胁模型决策树](https://owaspai.org/go/threatmodel/)有助于缩小适用的 Exchange 威胁范围；请将选定的威胁记录在威胁模型中，并通过本指南的生命周期落实控制措施。

> 版本说明：`OWASP LLM Top 10` 2025 版已正式发布并定稿，但 `OWASP Machine Learning Security Top 10` 仍处于草案状态（约为 `v0.3` 版本）。因此，本指南中的标识符 `ML01`–`ML10` 仅作为工作参考使用，在 OWASP 最终正式版发布时可能会有所变动。

### 参考与来源映射

**框架与标准**
- [风险分析（Risk analysis）](https://owaspai.org/go/riskanalysis/)
- [威胁建模决策树（Threat modeling decision tree）](https://owaspai.org/go/threatmodel/)
- [威胁概览（Threats overview）](https://owaspai.org/go/threatsoverview/)

**实施指南（本指南）**
- [攻击面矩阵](#攻击面矩阵)
- [威胁建模的预期产出](#威胁建模的预期产出)
- [应用于 ML 资产的 STRIDE 与 FMEA](11-governance-evidence.md#应用于-ml-资产的-stride-与-fmea)（第 11 章）

## 攻击面矩阵

| 攻击面 | 示例威胁 | 推荐控制措施 |
|---|---|---|
| 数据 | `Data Poisoning`、数据泄露、质量缺陷 | 校验、`PII Masking`、`Lineage` |
| 模型 | `Backdoor`、模型窃取、`Model Inversion` | 安全测试、在组织控制制品时进行签名、访问控制 |
| 托管 AI API | 提供商配置错误、不安全的提示词路径、薄弱的租户边界、未受管理的 API 密钥 | 责任共担记录、网关、DLP、密钥代理、供应商配置审查 |
| 供应链 | 被投毒的模型或软件包、`Typosquatting` | `SBOM`、`AI-BOM`、`Allowlist`、扫描 |
| `RAG` | `Retrieval Poisoning`、文档泄露 | `Ingest` 控制、租户隔离、泄露测试 |
| 智能体（Intelligent agent） | 工具误用/滥用（`ASI02`）、权限提升、记忆投毒、被投毒的文件 | 六域智能体模型、`Intent Gate`、作用域受限的工具、HITL — [第 8 章](08-agentic-ai-security.md#智能体攻击面) |
| MCP / IDE 工具 | 工具投毒、影子 MCP（`MCP09`）、Schema 撤梯攻击 | MCP 网关、白名单、`mcps-audit` / Agent Scan — [第 7 章](07-llm-rag-security.md#模型上下文协议mcp安全) |
| 影子 AI | 将生产数据粘贴到消费级 LLM、个人 API 密钥 | AI-AUP、企业网关、CASB/DLP — [第 11 章](11-governance-evidence.md#影子-ai-治理) |
| 基础设施 / K8s | 开放的命名空间、未签名的镜像、GPU 内存泄露 | RBAC、NetworkPolicy、Kyverno、MIG — [第 16 章](16-kubernetes-deployment-reference.md) |
| 执行（Execution） | `Prompt Injection`、不安全输出 | `Gateway`、`Guardrail`、日志记录与监控 |

### 参考与来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM01`、`LLM02`、`LLM03`
- OWASP ML Top 10（草案）
- OWASP MCP Top 10：`MCP09`
- MITRE ATLAS：完整技术映射见[第 12 章](12-threat-control-tools-map.md#mitre-atlas-映射)
- OWASP AI Exchange：[AI 安全矩阵（AI security matrix）](https://owaspai.org/go/aisecuritymatrix/)

**实施指南（本指南）**
- 各行深入指南：[第 4 章 数据](04-data-security-privacy.md)、[第 5 章 供应链](05-model-artifact-supply-chain.md)、[第 7 章 RAG/MCP](07-llm-rag-security.md)、[第 8 章 智能体](08-agentic-ai-security.md)、[第 16 章 K8s](16-kubernetes-deployment-reference.md)

## 威胁建模的预期产出

威胁建模的产出必须是一份可执行的文档，而不仅仅是一份描述性报告。该文档必须明确说明：

- 哪些资产属于关键资产。
- 哪些威胁对实际系统架构具有现实意义。
- 哪些控制措施是强制性的。
- 哪些标准会导致模型发布被阻断。
- 必须为审计存储哪些证据。

### 参考与来源映射

**框架与标准**
- [风险分析 - 风险处置与剩余风险](https://owaspai.org/go/riskanalysis/)

**实施指南（本指南）**
- [MLSecOps 风险分析工作流](#mlsecops-风险分析工作流)
- [威胁模型模板](17-appendix-e-implementation-reference.md#e3-威胁模型模板)（附录 E.3）
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
