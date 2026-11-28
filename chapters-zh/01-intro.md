# 第 1 章：摘要与引言

> **参考模型：** *MLSecOps 参考模型与实践指南（MLSecOps Reference Model & Practical Guide）* **v1.5.0** —— 一个独立的开源参考模型、控制架构及**实施参考**（[附录 E](17-appendix-e-implementation-reference.md)），配有机器可读的 [`schemas/`](../schemas/zh/README.md) 和 [`policies/`](../policies/zh/README.md)。本指南并非 OWASP、NIST 或 ISO 官方标准，也不构成法律建议。

## 摘要

`MLSecOps` 是一套实用安全框架，用于在 AI 系统的整个生命周期内——从数据收集和模型训练，到部署、运行、监控和事件响应——保障系统安全。该方法将安全从一次性的发布前检查，转变为工程化、可度量、可重复且可审计的过程。

本指南聚焦于 AI 供应链威胁、`Adversarial ML`（对抗性机器学习）攻击、大语言模型（LLM）安全、`RAG` 系统、智能体（Agent）以及 `Runtime`（运行时）安全控制，旨在为在真实运营环境中开发或维护 `ML` 与 `AI` 系统的团队提供可落地的参考架构。

**问题：** 传统的 `DevSecOps` 控制措施不足以保障 AI 系统安全，因为安全风险已超越源代码本身，延伸至数据、模型、提示词（Prompt）、嵌入向量（Embedding）、检索流水线以及自主智能体。生产环境中 AI 系统的安全失效往往发生在应用代码层之外——包括训练数据、模型制品（Artifact）、`RAG` 索引以及运行时行为。

**方法与架构：** 本指南定义了一个独立的生命周期控制模型（`CP 1–10`）、阻断式发布与准入闸门（`CP 4, 7, 8` + `CP 9`）、机器可读的 [`Evidence Pack` Schema](../schemas/zh/README.md)、可执行的 [`OPA/Conftest` 准入策略](../policies/zh/README.md)，以及`Secure-by-Design`（安全内生设计）系统蓝图（[附录 E.7](17-appendix-e-implementation-reference.md#e7-安全设计实践示例)），并主要交叉映射至 **`ISO/IEC 27090:2026`**、`ISO/IEC 42001`、`MITRE ATLAS`、`NIST AI RMF` 与 `IR 8596`、`OpenSSF MLSecOps`、`CSA MAESTRO` 以及截至 2026 年底的 `OWASP` 相关标准。

**设计论点：** 唯有作为一条在模型外部强制执行的连续、可审计流程——覆盖从数据与制品到准入、运行时与 SOC 的全过程——AI 系统安全才具备可辩护性，而非依赖周期性检查清单或提示词层过滤器。本参考模型提出了原创性的运营架构与控制设计；它是一份工程参考，而非实证综述。

**局限性：** 本指南主要面向企业级 ML/LLM/Agent 系统；`Edge/IoT/CPS` 领域、安全工程（Safety Engineering）以及特定行业的法律合规要求仅作简要涉及，需要借助专门资源加以补充。

**关键词：** `MLSecOps`、`LLM Security`、`RAG Security`、`Agentic AI`、`Adversarial ML`、`AI Supply Chain`、`Model Signing`、`Lifecycle Security Controls`、`Evidence Pack`、`AI Governance`。

### 指南概览

| | |
|---|---|
| **目标受众** | AI 安全、`AppSec`、`DevSecOps`、ML / `MLOps` 工程师、架构师及治理相关方 |
| **目标** | 提供可落地的生命周期控制架构，并将其映射至 AI 安全标准 |
| **核心输出** | 生命周期控制点、发布/准入闸门、`Evidence Pack` Schema、`OPA/Rego` 示例、威胁—控制映射、`Secure-by-Design` 蓝图（[附录 E](17-appendix-e-implementation-reference.md)） |
| **适用范围** | 生产环境中的企业级 ML、LLM、RAG 与智能体（Agent）系统 |
| **未深入覆盖的内容** | 安全工程（Safety Engineering）、行业专项法规、`Edge`/`IoT`/`CPS`（见上文[局限性](#摘要)） |

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)
- MITRE ATLAS
- NIST AI RMF
- ISO/IEC 42001
- OpenSSF MLSecOps 白皮书 (2025)
- CSA MAESTRO —— 完整参考文献见[第 15 章参考文献](15-conclusion-appendix.md#参考文献)

## 引言

在传统软件领域，`DevSecOps` 成功缩小了开发、运维与安全之间的鸿沟。然而，AI 系统具有若干根本性特征，使得同一套安全模型对其而言不再充分。

尽管 AI 安全框架的数量不断增长，从业者仍然缺乏一份单一的、面向实施的参考资料，能够将整个 AI 生命周期中的威胁、控制措施、治理与运营部署串联起来。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange
- NIST AI RMF
- OpenSSF MLSecOps 白皮书 (2025)

**实施指南（本指南）**
- [为什么本指南至关重要](#为什么本指南至关重要)
- [本指南在 ISO/IEC 27090、OWASP、OpenSSF 和 NIST 之外增加了什么](#本指南在-isoiec-27090owaspopenssf-和-nist-之外增加了什么)

## 为什么本指南至关重要

**适用对象：** 负责生产环境中 AI 系统的安全工程师、`AppSec` 团队、`DevSecOps` 从业者、ML 与 `MLOps` 工程师、平台负责人以及治理相关方。

AI 系统引入了传统 `DevSecOps` 和 `MLOps` 实践未能充分应对的安全风险——包括模型制品、训练数据、提示词、`RAG` 流水线、智能体、运行时行为以及 AI 供应链依赖。

针对这些主题的安全指导分散在多个框架和出版物中（`OWASP`、`MITRE ATLAS`、`NIST AI RMF`、`ISO/IEC 42001`、`OpenSSF`、`CSA MAESTRO`）。本指南帮助从业者将这些指导转化为可在真实部署中落地的**生命周期控制措施**。

**解决的核心问题：** 团队需要一份单一、面向实施的参考资料，用于识别 AI 特有风险、选择控制措施、定义发布闸门并生成可审计证据——同时无需将任何单一框架视为唯一权威来源。

**阅读本指南后，您将能够：**

- 识别贯穿 ML 生命周期的 AI 特有安全风险；
- 将威胁映射至具体的安全控制措施及框架参考；
- 为 AI 系统定义发布闸门和证据要求；
- 为治理或安全审查构建可审计的 `Evidence Pack` 输出；
- 根据风险、成熟度和部署上下文确定控制措施的优先级。

**实用要点：** 生命周期控制点与发布决策（[第 6 章](06-pipeline.md)）、威胁—控制—工具映射（[第 12 章](12-threat-control-tools-map.md)）、架构卡片与剧本（Playbook）（[附录 E](17-appendix-e-implementation-reference.md)），以及按角色划分的阅读路径（[如何使用本指南](#如何使用本指南)、[GETTING-STARTED.md](../GETTING-STARTED.zh.md)）。

本指南超越了高层次框架检查清单的局限，定义了一套完整的端到端运营控制架构——覆盖从数据与制品到准入、运行时与 SOC 的全过程——使团队能够在真实生产环境中强制执行。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**（*Cybersecurity — AI — Addressing security threats and compromises to AI systems*，主要技术基准）
- ISO/IEC 42001 · NIST AI RMF · MITRE ATLAS · OpenSSF MLSecOps 白皮书 (2025) · CSA MAESTRO
- OWASP LLM Top 10 (2025) 与 OWASP AI Exchange（完整引文见[第 15 章参考文献](15-conclusion-appendix.md#参考文献)）

## 本指南在 ISO/IEC 27090、OWASP、OpenSSF 和 NIST 之外增加了什么

本项目定义了一个**独立的运营参考架构**，将其交叉映射至已发布的标准（`ISO/IEC 27090:2026`、`ISO/IEC 42001`、`MITRE ATLAS`、`NIST AI RMF`、`OpenSSF`、`CSA MAESTRO`、`OWASP`），而不仅仅是对它们进行摘要。其核心架构与工程贡献如下：

| # | 贡献 | 阅读位置 |
|---|---|---|
| 1 | **十个生命周期控制点（`CP 1–10`）**，在一条连续主线中贯穿数据、模型、RAG、智能体与运行时 | [第 6 章](06-pipeline.md) |
| 2 | 位于 **CP 4、7、8** 的**阻断式发布决策**（CP 7 在 Level 2+ 级别起阻断作用），并绑定至强制性的 **CP 9 完整性/准入检查点**，以消除 TOCTOU 间隙 | [第 6 章 —— 发布决策模型](06-pipeline.md#发布决策模型) |
| 3 | 面向每次发布的可审计 **`Evidence Pack`** —— 配备**机器可读的 JSON Schema** 与**可执行的 OPA/Conftest 准入策略** | [第 11 章](11-governance-evidence.md#机器可读的-evidence-pack) · [`schemas/`](../schemas/zh/README.md) · [`policies/`](../policies/zh/README.md) |
| 4 | **`Secure-by-Design` 蓝图**与运营模式，端到端贯通威胁建模、运行时、SOC 与治理 | [附录 E](17-appendix-e-implementation-reference.md#e7-安全设计实践示例) · 第 2 → 6 → 7/8 → 10 → 11 章 |

如需架构卡片、决策矩阵、可填写模板、剧本及端到端架构示例，请查阅[附录 E：实施参考](17-appendix-e-implementation-reference.md)。

### 参考资料 / 来源映射

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [附录 E.7 —— Secure-by-Design 实战示例](17-appendix-e-implementation-reference.md#e7-安全设计实践示例)

## 前提基础与本指南未覆盖的范围

本指南定位为 **AI 安全实施层**。它假设已具备——且自身并不提供——以下基础：

- **通用信息安全管理体系（ISMS）。** ISO/IEC 27001 第 4–10 条款（组织环境、安全方针、风险处置与适用性声明、内部审核、管理评审、纠正措施）及其非技术性附录 A 主题（人员/人力资源安全、物理安全、业务连续性与备份、密码策略）属于**前置条件**，而非本指南内容。
- **AI 管理体系（AIMS）。** ISO/IEC 42001 第 4–10 条款——AI 方针、AI 系统影响评估、目标、能力、内部审核、管理评审、不符合项——位于本指南技术控制措施之上。
- **安全之外的 AI 风险。** 本指南管理的是**安全风险**（攻击者 -> 资产 -> 控制），这只是 AI 风险的一个子集。公平性、功能安全（Safety）、社会与环境影响、基本权利、问责制及可解释性风险必须通过 ISO/IEC 23894 和 ISO/IEC 42001 进行管理。

本指南中的框架对齐属于**主题对齐，而非逐条款合规性映射**。以《欧盟人工智能法案》（EU AI Act）为例，本指南**未**覆盖的监管义务包括：禁止的实践（第 5 条）、高风险分类（第 6 条 / 附录 III）、合格评定与 CE 标志（第 43/47/48 条）、欧盟数据库注册（第 49 条）、基本权利影响评估（第 27 条）、合成内容透明度（第 50 条）、通用人工智能（GPAI）/ 系统性风险义务（第 51–55 条）、严重事件报告（第 73 条）以及质量管理体系（第 17 条）。针对这些要求，请依据上述标准及您所在组织的法务/合规流程执行。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 27001 (ISMS)
- ISO/IEC 42001 (AIMS)
- ISO/IEC 23894（AI 风险管理）
- 欧盟人工智能法案（EU AI Act，Regulation (EU) 2024/1689）

**范围边界说明**
- *上述标准与法规（`ISO/IEC 27001`、`ISO/IEC 42001`、`ISO/IEC 23894`、`EU AI Act`）对于本指南排除的法律与管理体系义务而言，仍为权威依据。*

## 如何使用本指南

读者无需按顺序通读每一章。请根据角色和架构选用以下阅读路径——并非每一章都适用于所有部署场景。

| 如果您的角色是…… | 从这里开始 | 接着阅读 |
|---|---|---|
| 高管 / 风险负责人 | [AI 威胁面（高管概览）](#ai-威胁面高管概览)、[第 2 章 范围](02-scope-risk-threat-model.md) | [第 14 章 成熟度](14-maturity-roadmap.md)、[第 11 章 治理](11-governance-evidence.md) |
| 安全工程师 | [第 2 章 威胁模型](02-scope-risk-threat-model.md)、[第 3 章 威胁](03-threat-landscape.md) | [第 6 章 生命周期控制](06-pipeline.md)、[第 12 章 映射](12-threat-control-tools-map.md) |
| ML / MLOps 工程师 | [第 6 章 生命周期控制](06-pipeline.md)、[第 5 章 供应链](05-model-artifact-supply-chain.md) | [第 4 章 数据](04-data-security-privacy.md)、[第 9 章 反模式](09-anti-patterns.md) |
| LLM / RAG 构建者 | [第 7 章 LLM/RAG](07-llm-rag-security.md) | 若存在工具/智能体，阅读[第 8 章 智能体](08-agentic-ai-security.md) |
| 平台 / K8s 负责人 | [第 16 章 K8s 参考](16-kubernetes-deployment-reference.md) | [第 7 章 网关/MCP](07-llm-rag-security.md)、[第 10 章 SOC](10-monitoring-soc-ir.md) |
| 仅使用托管 AI API（无训练） | [第 2 章 托管 AI](02-scope-risk-threat-model.md#托管-ai-服务安全参考) | [第 7 章 运行时](07-llm-rag-security.md)、[附录 D 托管 AI](15-conclusion-appendix.md#附录-d托管-ai-服务安全参考) |
| **生产环境实施** | [附录 E 实施参考](17-appendix-e-implementation-reference.md) | [第 6 章](06-pipeline.md)、[第 12 章 映射](12-threat-control-tools-map.md) |

完整阅读路径见 [TABLE-OF-CONTENTS.md](TABLE-OF-CONTENTS.md#阅读路径)。工具命令示例属于可选实施细节，参见[第 12 章附录](12-threat-control-tools-map.md#附录参考性工具命令参考)。

### 参考资料 / 来源映射

**实施指南（本指南）**
- [阅读路径](TABLE-OF-CONTENTS.md#阅读路径)
- [附录 E](17-appendix-e-implementation-reference.md)
- [GETTING-STARTED.md](../GETTING-STARTED.zh.md)

## 为何 DevSecOps 不再充分

| 特征 | 安全影响 |
|---|---|
| 对数据的高度依赖 | 数据质量、隐私与完整性直接决定模型行为。 |
| 概率性行为 | 测试通过并不能保证同一攻击不会在 `Production` 中复现。 |
| 更广泛的攻击面 | 除代码外，数据、模型、`Artifact`、提示词、记忆（Memory）、工具以及 `Retrieval`（检索）均可被攻击。 |
| 环境易变性 | `Data Drift`（数据漂移）、依赖变更以及用户模式变化，可能使昨天安全的模型今天变得不再安全。 |

AI 系统中的概率性行为带来了严峻的安全差异。在传统软件中，相同输入通常产生相同输出；但在 AI 模型中，相同的提示词或数据可能因对话上下文、`temperature` 等模型参数设置、模型版本或在 `RAG` 中检索到的数据不同而产生不同响应。从安全视角看，这意味着单次测试通过并不能保证攻击会在 `Production` 中稳定重现（或永不发生）；许多攻击（如 `Prompt Injection`）仅在特定上下文组合下生效——不同于具有固定、完全可预测输入的经典 `SQL Injection`。

`MLSecOps` 意味着安全不再只是发布前的一个阶段。安全必须被嵌入模型生命周期的每一个决策点：数据进入时、选择基础模型时、训练阶段、评估阶段、签名阶段、部署阶段、接收用户请求时、调用工具时、检索文档时以及监控模型行为时。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：AI 风险与传统软件的差异特征（Map 功能域）
- OWASP AI Exchange：[AI 安全概览](https://owaspai.org/go/about/)

**实施指南（本指南）**
- [MLSecOps 与 DevSecOps 的关系](#mlsecops-与-devsecops-的关系)

## AI 威胁面（高管概览）

AI 系统中的威胁跨越多个层级——而不仅限于应用代码层。下表旨在后续章节展开详细分析之前，帮助安全团队快速建立全局认知。

| 层级 | 示例风险 |
|---|---|
| 数据层 | `Data Poisoning`（数据投毒）、敏感数据泄露、训练数据提取 |
| 模型层 | `Backdoor`（后门）、权重篡改、模型窃取、`Model Inversion`（模型反演） |
| 应用层 | `Prompt Injection`（提示词注入）、`RAG`/`Retrieval Poisoning`（检索投毒）、`Tool Misuse`/`Tool Abuse`（工具滥用，`ASI02`）、MCP 工具投毒、不安全的输出处理 |
| 治理层（并行） | 影子 AI（未经批准的 LLM 使用）、IDE 中未受治理的 MCP —— 控制措施：AI-AUP、企业网关、MCP 白名单（[第 11 章](11-governance-evidence.md#影子-ai-治理)、[第 7 章 MCP](07-llm-rag-security.md#模型上下文协议mcp安全)） |
| 基础设施层 | 开放的 K8s 命名空间、未签名镜像、GPU 内存泄露 —— 控制措施：RBAC、NetworkPolicy、签名校验（[第 16 章](16-kubernetes-deployment-reference.md)） |
| 运行时层 | `Data Drift`、对抗逃逸、护栏绕过、未受监控的智能体操作 |

> 自主/进攻性 AI 威胁见[第 3 章](03-threat-landscape.md)。智能体参考架构、六维攻击面及控制措施见[第 8 章](08-agentic-ai-security.md)。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM01` 提示词注入、`LLM03` 供应链
- MITRE ATLAS：各战术/技术层级对应上表各行 —— 见[第 12 章 ATLAS 映射表](12-threat-control-tools-map.md#mitre-atlas-映射)
- OWASP Agentic：`ASI02` 工具滥用

**实施指南（本指南）**
- [攻击面矩阵](02-scope-risk-threat-model.md#攻击面矩阵)（第 2 章）

## MLSecOps 原则

以下原则定义了在整个 AI 生命周期中如何做出安全决策：

| # | 原则 | 摘要 |
|---|---|---|
| 1 | **先有证据，再行部署** | 未附带可追溯安全证据的 AI 制品不得进入生产环境。 |
| 2 | **显式发布决策** | 仅在基于风险的**发布决策**（CP 4 / 7 / 8）通过后才进行训练与评估；**随后**在入库/部署前完成**完整性检查点**（CP 9：签名/校验或托管配置证据）。 |
| 3 | **持续运行时验证** | 持续监控生产行为；对漂移、注入和工具滥用进行检测与响应。 |
| 4 | **可追溯的 AI 供应链** | `SBOM`、`AI-BOM`、签名与溯源记录模型来源、数据血缘及测试历史。 |
| 5 | **基于威胁建模的控制** | 控制措施与具体架构和风险相匹配——而非照搬通用的 AI 安全检查清单。 |
| 6 | **可度量、可重复、可审计的过程** | 安全决策依据明确标准执行，在每次构建或重训练时运行，并留存可供审查的记录。 |

**实践中的原则 1：** 证据必须证明数据来自何处、模型如何构建、运行了哪些测试、由谁批准发布、哪些 `Artifact` 已签名，以及在运行时监控了哪些行为。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern / Map / Measure / Manage（原则 1–3、6）
- OpenSSF MLSecOps 白皮书 (2025)：供应链可追溯性（原则 4）

## 安全内生设计（Secure by design）

`Prompt Injection` 无法在模型层得到可靠根治：`LLM` 将系统指令、用户输入和检索数据作为单一、无差别的 Token 流接收，无法可靠地区分受信任指令与不受信任数据。自适应攻击者只需找到一种有效措辞即可突破，因此任何提示词加固或分类器都无法彻底消除该风险。`MLSecOps` 的应对方式是架构级的——设计系统时应确保：即使模型遵从了被注入的指令，它依然无法超越用户权限或独立执行具有实质后果的操作。

| 原则 | 实践含义 |
|---|---|
| 假设已被攻破 | 按“模型会遵从攻击者指令”来设计系统；当这种情况发生时，控制措施必须依然有效。 |
| 授权置于模型之外 | 访问控制决策必须由确定性代码、身份体系与策略来强制执行——绝不能交由模型或系统提示词决定。 |
| 遏制而非根治 | 被诱导或攻破的模型不得超越用户授权、外泄数据或在未经辅助确认的情况下执行具有后果的操作。 |
| 诚实面对残余风险 | 未经授权的*操作*在很大程度上是可防范的（`LLM06`、`Intent Gate`）；通过已授权通道导致的未经授权*信息泄露*，以及因受污染上下文引起的*回答失真*（`LLM09`），只能被降低而无法完全消除。 |

这是一种设计立场，而非单一控制措施。后续章节将在数据层（[第 4 章](04-data-security-privacy.md#安全设计secure-by-design)）、LLM/RAG 运行时层（[第 7 章](07-llm-rag-security.md#安全设计默认原则secure-by-design)）以及智能体行动层（[第 8 章](08-agentic-ai-security.md)）逐层落实这一立场。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM01` 提示词注入；`LLM06` 过度代理；`LLM09` 虚假信息
- MITRE ATLAS：`AML.T0051` LLM 提示词注入
- NIST AI RMF：Manage（残余风险与缓解措施）

**前沿 / 研究**
- CaMeL：*Defeating Prompt Injections by Design*（[arXiv:2503.18813](https://arxiv.org/abs/2503.18813)）—— 通过架构设计实现提示词注入遏制

**实施指南（本指南）**
- [第 7 章 —— 提示词注入防御：从过滤器到架构](07-llm-rag-security.md#提示词注入防御从过滤器到架构)（控制流隔离，L0–L3）
- [第 4 章 —— Secure by design](04-data-security-privacy.md#安全设计secure-by-design)；[第 7 章 —— Secure by design](07-llm-rag-security.md#安全设计默认原则secure-by-design)（授权与输出通道默认策略）
- [MLSecOps 原则](#mlsecops-原则)

## MLSecOps 与 DevSecOps 的关系

`DevSecOps` 为代码、基础设施、依赖项、容器、密钥以及 `CI/CD` 的安全提供了基础。`MLSecOps` 将这一基础扩展至 AI 特有资产：数据、模型、`Model Registry`（模型仓库）、`Prompt`、`Embedding`、`Vector DB`（向量数据库）、`RAG` 以及智能体。`Feature Store`（特征存储）安全（访问控制、血缘追踪、特征中的 PII）在[第 4 章](04-data-security-privacy.md)中阐述。

| 维度 | `DevSecOps` | `MLSecOps` |
|---|---|---|
| 核心资产 | 代码、镜像、依赖包 | 数据、模型、嵌入向量、提示词 |
| 供应链制品 | 软件包、容器镜像 | 模型权重、数据集、向量索引、提示词模板 |
| 安全测试 | SAST、SCA、DAST | 对抗测试、LLM 红队测试、后门扫描 |
| 攻击面 | API、容器、IaC | 推理 API、RAG、智能体工具、GPU 内存 |
| 晋级控制 | 构建与部署闸门 | 在训练/配置、评估、完整性检查与部署前进行基于风险的发布决策 |
| 监控 | 日志、指标、告警 | 漂移、提示词注入、工具滥用 |
| 证据 | SBOM、证明（Attestation） | SBOM + `AI-BOM`、模型签名、`Evidence Pack` |

`MLSecOps` 并不取代 `DevSecOps`；缺乏稳固的 `DevSecOps` 基础，`MLSecOps` 便无从维系。两者必须共同融入组织的交付与运营生命周期中。

### AI 供应链证据（`AI-BOM`）

`AI-BOM` 针对 AI 特有制品对 `SBOM` 进行了扩展。它至少应当描述模型来源、数据集血缘、训练框架、微调历史、依赖项、评估结果、安全测试以及部署制品。完整要求、工具链与生命周期集成方案见[第 5 章](05-model-artifact-supply-chain.md)。

```mermaid
flowchart TB
    DevSecOps["DevSecOps: Code, CI/CD, Infra, Secrets"] --> MLSecOps[MLSecOps]
    MLSecOps --> Data[Data Security]
    MLSecOps --> Model[Model and Artifact Security]
    MLSecOps --> Lifecycle[Lifecycle Security Controls]
    MLSecOps --> Runtime[AI Runtime Guardrails]
    MLSecOps --> SOC[Monitoring and SOC]
```

![](../assets/diagrams/01-intro_01.png)
*图 - MLSecOps 如何将 DevSecOps 基础扩展至 AI 特有资产以及 SBOM、AI-BOM 等供应链证据。*

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：MLOps 与 MLSecOps 资产对比
- SPDX / CycloneDX：SBOM 与 `AI-BOM` 规范工作

**实施指南（本指南）**
- [SBOM 与 AI-BOM](05-model-artifact-supply-chain.md#sbom-与-ai-bom)（第 5 章）

## 生命周期概览

以下生命周期为本指南其余内容提供了概念基础。

```mermaid
flowchart LR
    A[Data Ingest] --> B["Train / Fine-tune"]
    B --> C[Evaluate]
    C --> D[Security Test]
    D --> E["Sign & Register"]
    E --> F[Deploy]
    F --> G[Runtime Monitor]
    G --> H[SOC / IR]
    H -.-> A
```

![](../assets/diagrams/01-intro_02.png)
*图 - 构成指南主体结构的端到端 MLSecOps 生命周期阶段：从数据摄取到运行时与 SOC。*

该生命周期中的每个阶段都对应[第 6 章](06-pipeline.md)所述的安全控制点、证据收集与发布决策。下表将这一高管视角（8 个阶段）映射至第 6 章中的 10 阶段生命周期控制模型。该模型刻意保持与具体实现无关；组织可根据自身架构与成熟度，通过 CI/CD、MLOps 平台、人工审批流程或托管 AI 服务治理来予以落地。

| 高管视角生命周期（第 1 章） | 生命周期控制点（第 6 章） |
|---|---|
| 数据摄取（Data Ingest） | 1 `Initiate Change`、2 `Load Artifacts`、3 `Security & Quality Review`、4 `Data / Artifact Decision Point` |
| 训练 / 微调（Train / Fine-tune） | 5 `Train or Configure` |
| 评估（Evaluate） | 6 `Evaluate Model` |
| 安全测试（Security Test） | 7 `Security Validation` |
| 签名与注册（Sign & Register） | **8** `Release Decision`（批准），**随后 9** `Integrity and Provenance`（签名/证明/校验或托管配置证据） |
| 部署（Deploy） | **9** 服务前校验（verify-before-serve）+ **10** `Store & Monitor`（仓库与服务路径） |
| 运行时监控（Runtime Monitor） | 10 `Store & Monitor`（遥测、护栏、金丝雀/影子发布） |
| SOC / IR | 10 `Store & Monitor` + [第 10 章](10-monitoring-soc-ir.md) SOC 集成 |

> **与 OpenSSF 的关系：** `MLSecOps` 这一术语亦被 [OpenSSF Secure MLOps 白皮书 (2025)](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf) 所采用。本项目是一个**独立的开源参考模型**——并非由 OpenSSF 发布、背书或维护。在概念存在交集之处，我们在[第 11 章](11-governance-evidence.md)中进行了明确的控制交叉映射；本参考架构定义了自身独立的 10 点生命周期控制模型、发布/准入闸门、机器可读的 `Evidence Pack` 以及 `Secure-by-Design` 蓝图。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：生命周期阶段 —— 映射关系见[第 11 章](11-governance-evidence.md#openssf-mlsecops-映射2025-年白皮书)

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）—— 映射表中的 10 点模型即本指南的运营执行层

## 与 ISO/IEC 27090:2026 的关系

[**ISO/IEC 27090:2026**](https://www.iso.org/standard/27090.html)（*Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*，ISO/IEC JTC 1/SC 27，2026 年 10 月）是本指南各技术章节中引用最核心的国际标准，凡涉及 AI 特有网络安全威胁及缓解措施与社区分类体系交集之处均予以引用。与其他指导性标准一样，ISO/IEC 27090:2026 本身**不可直接用于认证**——它提供 AI 特有的威胁与控制层，为基于 **ISO/IEC 27001** 和 **ISO/IEC 42001** 的风险评估提供输入。

| ISO/IEC 27090:2026 条款 / 附录 | 标准中的范围 | 本指南的落地位置 |
|---|---|---|
| **第 5 条**（`5.1` 概述） | 在整个 AI 生命周期中应用类似 ISO/IEC 27002 的基于风险的控制措施、治理、威胁建模、供应链及红队测试 | [第 2 章](02-scope-risk-threat-model.md) · [第 5 章](05-model-artifact-supply-chain.md) · [第 6 章](06-pipeline.md) |
| **第 6.2 与 6.7 条** | 数据投毒（`6.2`）与直接模型投毒（`6.7`） | [第 4 章](04-data-security-privacy.md) · [第 5 章](05-model-artifact-supply-chain.md)（`CP 2, CP 4, CP 9`） |
| **第 6.3 与 6.5 条** | 对抗逃逸（`6.3`）与模型外泄/窃取（`6.5`） | [第 5 章](05-model-artifact-supply-chain.md) · [第 12 章](12-threat-control-tools-map.md)（`CP 7`） |
| **第 6.4、6.6 与 6.8 条** | 成员推断（`6.4`）、模型反演（`6.6`）以及敏感模型输出（`6.8`） | [第 4 章](04-data-security-privacy.md) · [第 7 章](07-llm-rag-security.md)（`KV Cache` / 嵌入隐私） |
| **第 6.9 与 6.10 条** | 直接/间接提示词注入（`6.9`）以及包含注入攻击的模型输出（`6.10`） | [第 7 章](07-llm-rag-security.md) · [第 8 章](08-agentic-ai-security.md)（`AI Gateway`、`L0–L3`、输出净化） |
| **第 6.11 条** | 数据局限性（`6.11.2`）、非预期行为治理（`6.11.3`）、智能体最小权限与 AI 溯源（`6.11.4`） | [第 4 章](04-data-security-privacy.md) · [第 5 章](05-model-artifact-supply-chain.md) · [第 8 章](08-agentic-ai-security.md)（`Intent Gate`、`CP 9`） |
| **第 7 条**（`7.1–7.9`） | 缓解措施交互与防御冲突、生命周期保障连续性、开发加固、日志记录及限流 | [第 6 章](06-pipeline.md) · [第 10 章](10-monitoring-soc-ir.md)（`CP 4/7/8 ↔ CP 9`、SIEM、速率限制） |
| **附录 A、B 与 C** | 生命周期/资产威胁映射（`A`）、传统攻击的 AI 变体（`B`）、分布式/联邦机器学习（`C`） | [第 5 章 联邦学习](05-model-artifact-supply-chain.md#联邦学习) · [第 6 章](06-pipeline.md) · [第 12 章](12-threat-control-tools-map.md) |

快速查阅请参见[附录：ISO/IEC 27090:2026 条款交叉引用](15-conclusion-appendix.md#附录isoiec-270902026-条款交叉引用)。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 5 条、第 6 条（`6.1–6.11`）、第 7 条（`7.1–7.9`）及附录 A–C（https://www.iso.org/standard/27090.html ）
- ISO/IEC 42001 与 ISO/IEC 27001 / 27002（管理体系与基线安全上下文）

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章） · [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）

## 与 OWASP 项目的关系

本指南对现有的 OWASP AI 安全资源形成补充——在两者覆盖同一 AI 安全领域时以 **ISO/IEC 27090:2026** 为优先基准：

| OWASP 项目 | 主要角色 | 本指南如何使用它 |
|---|---|---|
| **`OWASP AI Exchange`** | 开放社区威胁、控制与测试配套资源（为 `ISO/IEC 27090:2026` 贡献了大量基础内容） | 作为补充性的开放访问分类体系，提供从 `ISO/IEC 27090:2026` 引用的控制措施背后的深入技术原理 |
| `OWASP Top 10 for LLM Applications` | LLM 应用的威胁类别 | 用作提示词注入、数据泄露、供应链、智能体风险及运行时控制的威胁分类 |
| `OWASP LLMSVS` / `AISVS` | 验证要求与测试预期 | 用作验证参考；本指南不重新定义详细的测试规程 |
| `OWASP MCP Top 10` 及 MCP 安全速查表 | MCP 特有风险与缓解措施 | 用于 MCP 网关、工具 Schema、影子 MCP 以及工具输出控制指导 |
| `OWASP Agentic Security Initiative` | 智能体威胁分类与控制措施 | 用于工具滥用、意图闸门（Intent Gate）、记忆投毒与多智能体边界 |
| `OWASP Machine Learning Security Top 10` | 经典 ML 威胁类别 | 在正式定稿前作为草案/工作术语加以引用 |

本指南的贡献在于**生命周期视角**：在数据、模型、供应链、RAG、智能体、运行时、SOC 与治理各环节中选型并编排控制措施。它并非 OWASP 验证标准、工具文档或法务/合规审查的替代品。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange
- OWASP Top 10 for LLM Applications (2025)
- OWASP LLMSVS / AISVS
- OWASP MCP Top 10
- OWASP Agentic Security Initiative
- OWASP ML Top 10（草案）—— 项目链接见[第 15 章参考文献](15-conclusion-appendix.md#参考文献)

## 与 OWASP AI Exchange 的关系

开源项目 [OWASP AI Exchange](https://owaspai.org) 为 **ISO/IEC 27090:2026** 贡献了大量基础材料，并继续作为获取详细威胁/控制原理与测试方法的开放获取配套资源。在两者重叠之处，本指南将 **ISO/IEC 27090:2026** 作为正式标准参考，同时结合 OWASP AI Exchange 提供开放永久链接和深入的运营示例。

| 问题 | 使用 **ISO/IEC 27090:2026 / OWASP AI Exchange** | 使用**本指南** |
|---|---|---|
| 适用哪些正式的 AI 威胁与缓解权衡？ | **ISO/IEC 27090:2026** 第 `5–7` 条（开放配套原理解析见 OWASP AI Exchange 威胁矩阵 / 元素周期表） | — |
| 如何深入测试提示词注入或对抗鲁棒性？ | AI 安全测试规程与工具评审 | 控制点 7 验收准则 + 第 12 章工具示例 |
| 如何运行完整的 AI 治理或隐私/GDPR 计划？ | GUARD 步骤、AI 隐私章节 | 影子 AI 运营（第 11 章）；运营数据控制（第 4 章） |
| 如何在 CI/CD 与生产环境中实施 MLSecOps？ | 通用控制描述 | 十个生命周期控制点、发布闸门、`Evidence Pack`、附录 E |
| 证据存放在何处？由谁阻断发布？ | 控制原理解释 | **发布决策 CP 4、7、8**；独立**完整性检查点 CP 9** 阻断入库/部署；Evidence Pack 保存审计追踪（第 6 章、第 11 章） |

**实务分工建议：** 先在 Exchange（或其[风险分析](https://owaspai.org/go/riskanalysis/)章节）开展威胁与控制选型，再使用本指南的生命周期模型对选定控制措施进行实施并留存证据。随着各章节可追溯性建设的推进，每节末尾的**参考资料 / 来源映射**区块均会同时标注 Exchange 主题与本指南章节。

### 参考资料 / 来源映射

**框架与标准**
- [OWASP AI Exchange - About](https://owaspai.org/go/about/)
- [AI at OWASP - positioning](https://owaspai.org/go/aiatowasp/)
- [Risk analysis](https://owaspai.org/go/riskanalysis/)
- [Periodic table of AI security](https://owaspai.org/go/periodictable/)

**实施指南（本指南）**
- [本指南增加的内容](#本指南在-isoiec-27090owaspopenssf-和-nist-之外增加了什么)
- [可追溯性约定](15-conclusion-appendix.md#可追溯性与来源映射规范)（第 15 章）
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [应先从哪个框架入手？](../GETTING-STARTED.zh.md#先看哪个框架)（`GETTING-STARTED.md`）

## 本指南的焦点及与 AISecOps 的区别

本指南专注于 `MLSecOps`：保障 `ML/AI` 系统从数据与训练，经由制品、生命周期控制、部署、运行时到监控的完整生命周期安全。

不应将 `MLSecOps` 与相近术语 `AISecOps` 相混淆，因为这是两个不同的领域：

| 术语 | 定义 | 核心问题 |
|---|---|---|
| `MLSecOps` | 模型生命周期与 AI 系统的安全（本指南的主题） | “如何安全地构建、发布并运行 AI 系统？” |
| `AISecOps` | 在安全运营自身中运用人工智能——在 `SOC` 中使用 AI 进行威胁检测、告警分诊、分析与自动化响应（依 NSFOCUS 定义，融合 `AIOps` + `AISec` + `SecOps`） | “如何使用 AI 来自动化安全运营？” |

简而言之：`MLSecOps` 意为“保障 AI 的安全（Securing AI）”，而 `AISecOps` 意为“用 AI 保障安全（Using AI for security）”。本指南完全处于 `MLSecOps` 领域，不涉足 `AISecOps` 范畴；不过在探讨与 `SOC` 集成的第 10 章中，会展示这两个领域之间的实际交汇点。

简言之，`MLSecOps` 应用了与 `DevSecOps` 相同的逻辑，但其保护对象是数据、模型、生命周期决策点、`Runtime` 以及 AI 系统的行为——而不仅仅是代码和基础设施。

### 参考资料 / 来源映射

**框架与标准**
- NSFOCUS：`AISecOps` 定义（AIOps + AISec + SecOps）

**实施指南（本指南）**
- [SOC 集成](10-monitoring-soc-ir.md#soc-集成)（第 10 章）—— MLSecOps 与 AISecOps 之间的实际接触点
