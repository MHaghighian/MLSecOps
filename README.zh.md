# MLSecOps 参考模型与实践指南

> **语言 / Languages:** [English (Default)](README.md) · [فارسی (Persian)](README.fa.md) · **中文 (简体)**

> **面向 AI 安全、LLM/RAG、智能体 AI（Agentic AI）与安全 MLOps 的开源 MLSecOps 参考模型与实践指南。**

[![Status](https://img.shields.io/badge/status-stable-blue)](i18n/zh/CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.0-lightgrey)](i18n/zh/CHANGELOG.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-mhaghighian.github.io%2FMLSecOps-blue)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-green.svg)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**MLSecOps 参考模型与实践指南**是一套面向**人工智能安全**、**机器学习安全**和**安全 MLOps** 的开源参考模型与工程手册，覆盖从数据与训练到部署、运行时监控、SOC 与治理的完整 ML 生命周期。

它定义了一套可落地的**生命周期控制模型（`CP 1–10`）**、机器可读的 **Evidence Pack JSON Schema**、**OPA/Conftest Policy-as-Code** 准入示例，以及覆盖生产级 AI 系统中的 **LLM 安全**、**RAG 安全**、**智能体 AI**、**MCP**、**AI 供应链安全**与 **DevSecOps** 模式的**安全设计（Secure-by-Design）**蓝图。本项目是独立的开源参考模型与指南——既非产品手册，也非 OWASP、NIST 或 ISO 官方标准。

**初次阅读？** 请先从[快速上手](GETTING-STARTED.zh.md)（术语 + 按角色路径）开始。请勿直接跳入第 7 章或第 12 章的中间部分。

| | |
|---|---|
| **在线阅读（推荐）** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **源码仓库** | [github.com/MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) |
| **作者** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) |
| **维护者网站** | [mhsec.me](https://mhsec.me) |
| **最新版本** | [v2.0.0](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.0) |
| **引用（DOI）** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) |
| **OpenSSF** | [Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## 适用人群

安全工程师、ML/MLOps 团队、架构师及风险负责人——适用于需要一份主要与 **ISO/IEC 27090:2026** 对齐，并结合 MITRE ATLAS、NIST AI RMF / IR 8596、ISO/IEC 42001、OpenSSF Secure MLOps、CSA MAESTRO 与 OWASP，且包含可操作控制、证据与推广落地指导的**实用型 MLSecOps** 参考手册的从业者。

---

## 本指南的增量价值

本项目定义了一套独立的 **MLSecOps 参考架构与控制模型**，并与 **ISO/IEC 27090:2026**、ISO/IEC 42001、MITRE ATLAS、NIST AI RMF / IR 8596、OpenSSF Secure MLOps、CSA MAESTRO 与 OWASP 进行了交叉映射。其核心工程贡献包括：

1. **十个生命周期控制点（`CP 1–10`）** — 从变更发起直至运行时与 SOC 的连续控制主线  
2. 在控制点 **4、7、8** 设置**阻断式发布决策**（`CP 7` 在 Level 2+ 启用阻断）——此外在 **`CP 9` 设置强制性的完整性/溯源检查点**，在准入阶段绑定至 `CP 8` 的摘要以消除 TOCTOU 间隙  
3. 每次发布对应一份**可审计的 `Evidence Pack`** — 配套机器可读 JSON Schema（[`schemas/`](schemas/zh/README.md)）、OPA/Conftest 准入与 Kubernetes 工作负载策略示例（[`policies/`](policies/zh/README.md)），以及配套静态扫描器/QA 工具（[`scripts/`](scripts/README.md) · `tests/`）  
4. **[实施参考](chapters-zh/17-appendix-e-implementation-reference.md)** — 架构卡片、决策矩阵、模板、操作手册（Playbook）及端到端 **Secure-by-Design** 系统蓝图（`E.7`）

了解更多：[第 1 章 — 本指南超越 ISO/IEC 27090、OWASP、OpenSSF 与 NIST 的增量价值](chapters-zh/01-intro.md#本指南在-isoiec-27090owaspopenssf-和-nist-之外增加了什么)。另请参阅[快速上手](GETTING-STARTED.zh.md)。

---

## MLSecOps 参考模型与实践指南 v2.0.0 如何与外部标准形成互补

本仓库**立足于**国际标准、社区威胁目录与专用安全工具之上，绝非为了取代它们。凡在威胁与缓解措施上存在交集之处，本指南均优先对齐 **`ISO/IEC 27090:2026`**，并将 `OWASP`、`MITRE ATLAS`、`CSA`、`OpenSSF`、`NIST` 与 `Google SAIF` 作为权威上游基础进行交叉映射。上游标准刻意保持**工具与厂商中立**；下表坦诚呈现双方的共同基础、外部标准的领先深度，以及本项目作为**可执行配套层**所提供的工程落地能力。

### 互补性技术全景矩阵（`MLSecOps 参考模型与实践指南 v2.0.0` 并列外部框架）

![MLSecOps 参考模型与实践指南 v2.0.0 — 互补性技术全景对比](assets/diagrams/standards-comparison-zh.png)

| 技术层级 / 能力 | **MLSecOps 参考模型与实践指南 v2.0.0** | `ISO/IEC 27090` | `OWASP AISVS` | `OWASP MLSVS / LLMSVS` | `OWASP Top 10 / AI Exch.` | `OpenSSF MLOps` | `CSA MAESTRO / AARM` | `Google SAIF` | `MITRE ATLAS` | `NIST AI RMF / ISO 42001` |
|---|---|---|---|---|---|---|---|---|---|---|
| **规范性 AI 受损与权衡定义**（`poisoning`、`evasion`、`MIA`、`inversion`、`Cl. 7`） | **对齐 + 门禁**（`Cl. 5–7 & Anx A–C` → `CP 4/7`） | **权威规范**（`Cl. 6–7`、`Annex C`） | 对齐（`C1, C2, C11`） | 部分（`MLSVS` 章程；`LLMSVS V2`） | **联合贡献**（`AI Exch.` 贡献至 `27090`） | 对齐（9 阶段生命周期） | 对齐（`L1–L2` 层） | 对齐（平台支柱） | 共同对抗基线 | 共同风险上下文 |
| **精细化 L1–L3 验证清单广度**（逐条可测试要求） | Schema 与 Rego 中的核心子集 | 高层控制原则 | **领先 (280+)**（`C1–C12` + `App. C`） | `LLMSVS V1–8`（`MLSVS`：`2023` 章程） | 检查清单（`LLM/MCP Top 10`） | 阶段控制映射 | 威胁网格（`L1–L7`/`R1–R9`） | 6 大原则 | 战术缓解措施 | **治理管理**（`42001` 附录） |
| **对抗者 TTP 与事件情报**（`AML.T*` 与实证案例） | 已映射（`第 3、10、13 章` & `E.5`） | 受损事件类型 | 威胁关联 | 聚焦 LLM | **权威清单**（`LLM/ASI/MCP Top 10`） | 流水线威胁 | **智能体 `L1–L7`** 多层模型 | 云端威胁模型 | **领先 (CTI)**（`AML.T*` + 案例） | `Map` 风险范围 |
| **供应链工具链与签名底座**（`SLSA`、`Sigstore`、`in-toto` v1、`DSSE`） | **Schema + Rego**（`in-toto` v1 / DSSE / Witness / AI-BOM） | 原则（`Cl. 6.11.4`、`Anx B`） | `C6` 检查清单 | `LLMSVS V2, V7` | `LLM03` 风险项 | **领先 (工具链)**（`SLSA` / `Sigstore` / `Rekor`） | `L1 / L6` 概念 | 企业控制 | `AML.T0010/18` TTP | `GV-SC` / `Cl. 8.4` |
| **智能体威胁建模与运行时授权**（`Intent Gate`、PDP、`AARM`） | **Rego + 桥接**（`pdpTimeoutFailClosed`、`AARM` 映射） | 最小权限（`Cl. 6.11.4`） | **领先 (`C9`)** 精细条目 | `LLMSVS V6` 清单 | `ASI` / `MCP` 专项 | 偏传统 MLOps | **领先 (规范)**（`MAESTRO` + `AARM R1–R9`） | HITL 云端模式 | `AML.T0053`、`T0110` | 监督治理 |
| **RAG、`KV Cache` 隔离与预训练 / 联邦学习**（`E.1.8`、`Annex C`） | **Schema + Rego**（`E.1.8`、`KV` 复用、备份吊销、第 5 章） | **领先 (联邦)**（`Annex C`） | `C3.5.2`、`C7–C8` 条目 | `LLMSVS V3–V5`（含 `V3` 在线学习） | `LLM08` RAG 与嵌入 | 通用训练阶段 | `L2 / L4` 数据与算力 | 训练底座 | `AML.T0070` 投毒 | `Annex B.7` 血缘 |
| **可执行 CI/CD 契约**（`Draft 2020-12` Schema + `Rego` + K8s `vLLM`） | **可执行配套层**（JSON Schema + Rego + K8s `vLLM`） | 工具中立标准 | 工具中立规范 | 清单 / 章程 | 百科与排名 | 白皮书 / 概念 | 架构 / 规范 | 高管 / 云端框架 | 对抗矩阵库 | 管理体系 / `CSF` |
| **内置模型二进制与 MCP 静态扫描**（`Pickle`、`GGUF`、`ONNX`、`MCP09`、18 用例） | **内置示例**（`ai_security_scan.py`：`12/12`、`0/6` FPR） | 交由外部工具 | 交由外部工具 | 列举社区工具 | 列举社区工具 | 指向 `Sigstore` | 仅规范（无扫描器） | 建议配合扫描器 | 检测指导 | `IR 8596` `CSF` |

### 共同技术基础与各框架专长分工

| 框架 / 标准 | 共同技术基础 | 外部框架在技术深度上保持领先的领域 | **MLSecOps v2.0.0** 作为可执行配套层的补充价值 |
|---|---|---|---|
| **MLSecOps 参考模型与实践指南 v2.0.0** *（本项目）* | 共享覆盖数据、训练、供应链、RAG/LLM、智能体/MCP、K8s 推理服务与 SOC 的全生命周期 AI 安全控制 | 依托上游规范性标准（`ISO/IEC 27090`）、详尽人工测试清单（`OWASP AISVS`）、威胁情报库（`MITRE ATLAS`）及专用生产工具（`ModelScan`、`Garak`、`Kyverno`、`Sigstore`） | 通过可运行的 Draft 2020-12 JSON Schema（`Evidence Pack`、`MLS-*` L1–L3）、Fail-Closed `OPA/Conftest` 准入策略（`CP 4/7/8 ↔ CP 9` + K8s `vLLM`）、`in-toto` v1 / `DSSE` / `Witness` / 私有 `Archivista` 模式、`E.1.8` 分布式预训练与确定性 18 用例扫描器将其串联落地 |
| **ISO/IEC 27090:2026** *（首要基线）* | 共同聚焦投毒、逃逸、MIA、反演、数据窃取、注入、供应链溯源与联邦学习（`Cl. 5–7`、`Anx A–C`） | 规范化的安全受损事件定义（`Cl. 6`）、鲁棒性–准确率–隐私缓解权衡分析（`Cl. 7`）及联邦学习威胁分类（`Annex C`） | 将文字要求转化为可运行的 `Evidence Pack` Schema、`CP 8 ↔ CP 9` 摘要绑定、`Managed-API` 哈希、`KV Cache` 与 `E.1.8` Rego 门禁及静态扫描检查 |
| **OWASP AISVS（`v1.01` 与 `1.02-dev`）** | 在训练数据完整性、RAG ACL、智能体沙箱、MCP 传输/Schema 安全与量化复测方面共享验证目标 | 覆盖 `C1–C12` + `Appendix C`（代码生成 AI）的 **280 余项 L1–L3 精细化人工审计条目** | 将核心要求（`C3.2.2`、`C3.5.2`、`C8.1.2`、`C8.2.2`、`C9.3.10–14`、`C9.5.8`、`C10.4.13–22`）落地至 Schema + Rego 门禁与静态检查（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`）（[标准对齐](references/zh/STANDARDS-ALIGNMENT.md)） |
| **OWASP MLSVS 与 LLMSVS** *（孵化验证项目）* | 在经典 ML 流水线（`MLSVS`）与 LLM 配置/记忆/智能体（`LLMSVS V1–V8`）领域共享验证愿景 | `LLMSVS` 提供包含在线持续权重学习漂移考量（`V3`）在内的 ASVS 风格 LLM 清单；`MLSVS`（`2023`）确立了 OWASP 面向 ML 信任与采购的项目主题 | 在经典 ML、LLM 与预训练全流程中交付持续维护、可机读验证的 Schema、Rego 准入策略与静态模型/MCP 扫描（目前 `MLSVS` 仅发布了项目章程） |
| **OWASP AI Exchange 与 LLM / Agentic / MCP Top 10** | 共享 `LLM01–10`、`MCP01–10` 与 `ASI*` 失效模式及运行时缓解措施社区分类体系 | 详尽的开放社区百科全书（`AI Exchange`）、快速的社区迭代更新及按风险排序的 Top 10 清单 | 将这些风险主题转化为阻断式 CI 门禁（`CP 4/7/8 ↔ CP 9`）、Kubernetes `vLLM` Rego 策略及规范化的 `MCP09` 哈希固定检查 |
| **OpenSSF *Visualizing Secure MLOps* (2025)** | 共享生命周期阶段划分（`CP 1–10` 对应 9 个 MLOps 阶段）与密码学供应链完整性目标 | 围绕 **`SLSA`**、**`Sigstore`/`Cosign`/`Rekor`** 与 OpenSSF 供应链工具构建的深度实况签名与溯源生态 | 补充 Draft 2020-12 `Evidence Pack` Schema、`in-toto` v1 / `DSSE` 封装、`Witness` Rego + 私有 `Archivista` 模式、`CP 8 ↔ CP 9` 摘要强制绑定、`Managed-API`、`KV Cache`、`E.1.8` 及模型二进制头部扫描器 |
| **CSA MAESTRO 与 AARM** | 共享多智能体威胁建模与工具执行前的运行时动作授权控制 | 深入的 **7 层智能体威胁建模**（`MAESTRO L1–L7`）与形式化**运行时动作授权规范**（`AARM R1–R9`） | 将 `L1–L7` 与 `R1–R9`（[AARM](references/zh/AARM-ALIGNMENT.md)）直接桥接至 `Evidence Pack` / Rego 发布门禁、MCP 扫描与全生命周期 SOC 剧本（`E.5`） |
| **Google SAIF** | 共享覆盖数据保护、流水线控制、供应链与运行时防御的 6 支柱原则 | 源于超大规模 ML 运营实践的企业级云平台架构防御模式 | 将原则转化为具体的 `CP 1–10` CI 门禁、`policies/k8s/` `vLLM` Rego 规则、`E.5` SOC 剧本与 `Evidence Pack` 契约 |
| **MITRE ATLAS** | 共享直接映射至流水线验证与 SOC 告警的对抗威胁词汇表 | 权威的攻击者技术/子技术矩阵（`AML.T*`）、杀伤链结构及真实世界 AI 安全事件案例库 | 将 `ATLAS` TTP 落地为可强制执行的发布阈值（`agentMisalignmentScore`、`redTeamPhasesCompleted`）、静态检测项（`MODEL-*`、`MCP-*`）及 SIEM 规则 |
| **NIST AI RMF / IR 8596 与 ISO/IEC 42001 / 23894** | 共享全生命周期风险管理（`Govern`/`Map`/`Measure`/`Manage`）与可审计的问责机制 | 全面的组织治理标准（`ISO 42001 Cl. 4–10`）、`IR 8596` `CSF 2.0` 检测/响应/恢复配置文件，以及公平性/社会风险等非安全维度 | 将管理体系条款连接至具体 CI/CD 准入门禁、Kubernetes 策略、已签名 `Evidence Pack`（`in-toto`/`DSSE`）凭据及 `E.5` 应急响应剧本 |

### 坦诚的优势与当前局限

**本参考模型最具优势之处：**
- **可执行的门禁机制（`CP 4 / 7 / 8 ↔ CP 9`）：** 将安全验证与绑定摘要的部署准入视为可强制执行的 CI/CD 契约，而非纯文字检查清单。
- **可执行配套产物与一致性规范：** 提供可运行的 Draft 2020-12 [`schemas/`](schemas/zh/README.md)（支持规范化 `https://in-toto.io/Statement/v1` + **DSSE** 封装：`--emit-intoto` / `--emit-dsse`）、**Witness**（`in-toto/witness`）与 **Archivista** 溯源图谱模式（[in-toto / Witness / Archivista 指南](references/zh/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/zh/witness-README.md)）、正式 `MLS-*` 一致性配置文件（`Levels 1–3`）、经过测试的 OPA/Conftest [`policies/`](policies/zh/README.md)（Evidence Pack + Kubernetes 推理工作负载），以及经受控基准测试验证的零依赖请求头/MCP 示例扫描器（[`scripts/ai_security_scan.py`](scripts/README.md)）（[`references/EVALUATION-BENCHMARK.md`](references/zh/EVALUATION-BENCHMARK.md)）。
- **覆盖现代 AI 全生命周期的广度：** 除经典 ML 外，同时涵盖 `Managed-API`、`Pretraining-Distributed`（`E.1.8` 中的 `DDP`/`FSDP`/`RLHF`/`DPO` 集群）、自托管模型、`KV Cache` 隔离（`PromptPeek`/`KV-Cloak`/`VReparo`）、向量数据库备份吊销、Docker Model Runner（`E.1.7`）及 `MCP09` 防 Rug-pull 固定校验。

**已知局限与缺口（设计上保持透明）：**
1. **单维护者开源项目：** 属于独立社区成果，不具备标准组织共识背书，也不可作为正式 ISO/OWASP 认证声明使用。
2. **受控基准测试而非纵向现场遥测：** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) 与单元/负向测试（`scripts/verify_repo.py`）在构造的 CVE 类测试夹具上确定性地验证了扫描器召回率、所含边界用例上的零误报以及策略准确性（`12/12` recall、`0/6` FPR、`7/7` policy fixtures），**而非**跨多个组织的生产环境事件下降纵向遥测数据。内置示例检查仅作为专用生产工具（`ModelScan`、`Garak`、`Promptfoo`、`Kyverno`、`Gitleaks`）的补充，绝不能替代它们。
3. **受版权保护的标准原文与仅限概念层面的边缘映射：** [标准对齐](references/zh/STANDARDS-ALIGNMENT.md)与[第 15 章](chapters-zh/15-conclusion-appendix.md#附录isoiec-270902026-条款交叉引用)按条款主题与要求交叉映射了 **ISO/IEC 27090:2026**、**ISO/IEC 42001**、**OWASP AISVS（`C1–C12`）**、**CSA MAESTRO（`L1–L7`）**、**NIST IR 8596** 与 **MITRE ATLAS**；受版权限制，从不复现 ISO/IEC 条款逐字原文，且 Google SAIF / NIST AI 600-1 仍保持为高层主题桥接。
4. **超大规模云厂商硬件芯片制造不在范围之内：** 虽然 `E.1.8` 覆盖自管理多节点 GPU 集群安全（`NCCL`/RoCE 隔离、Worker 证明、检查点签名、SFT 到 DPO 验证门禁），但底层定制芯片硬件互联制造仍属于云提供商的责任共担边界。

---

## 覆盖主题

| 领域 | 章节 / 重点 |
|------|------------------|
| **MLSecOps 与威胁建模** | 范围、风险、自主 AI 威胁 |
| **数据安全与隐私** | 训练数据、PII、数据增强机密性 |
| **AI / ML 供应链** | 模型产物、溯源（Provenance）、签名 |
| **安全 ML 生命周期** | 十个控制点、可在 CI/CD 中实施的发布决策、`Evidence Pack` |
| **LLM 安全与 RAG** | 网关、护栏、提示词注入、检索访问控制（ACL） |
| **智能体 AI 与 MCP** | 工具策略、意图门禁（Intent Gate）、受限作用域执行 |
| **运行时与 SOC** | 监控、检测、事件响应 |
| **治理与合规** | 证据体系、成熟度路线图、Kubernetes 模式 |

---

## 为什么需要 MLSecOps？

传统 DevSecOps 无法充分应对模型产物、训练数据、LLM、RAG、智能体或运行时 AI 风险。

**MLSecOps** 通过生命周期专属控制、证据生成与聚焦 AI 的治理来扩展现有安全实践——且无需替换您现有的 CI/CD 或 MLOps 平台。

---

## 核心特性

- 十点**生命周期控制模型**与发布决策点（`CP 8` 在准入时绑定至 `CP 9`）  
- 每次发布配套 **`Evidence Pack`** 方法论——以及机器可读 [`schemas/`](schemas/) 与 [`policies/`](policies/) 中的 OPA 示例  
- **[实施参考](chapters-zh/17-appendix-e-implementation-reference.md)** — 架构卡片、模板、操作手册  
- **威胁 / 控制 / 工具映射**（[第 12 章](chapters-zh/12-threat-control-tools-map.md)）  
- **LLM、RAG、智能体与 MCP** 安全（[第 7 章](chapters-zh/07-llm-rag-security.md) · [第 8 章](chapters-zh/08-agentic-ai-security.md)）  
- **AI 供应链**与模型产物安全（[第 5 章](chapters-zh/05-model-artifact-supply-chain.md)）  
- **Kubernetes** 参考模式（[第 16 章](chapters-zh/16-kubernetes-deployment-reference.md)）  
- SOC 集成、治理、案例研究与成熟度路线图  

---

## 快速开始

| | |
|---|---|
| **在线阅读** | [文档站点](https://mhaghighian.github.io/MLSecOps/) — 完整指南、搜索、目录 |
| **Markdown** | [目录](chapters-zh/TABLE-OF-CONTENTS.md) · [第 1 章](chapters-zh/01-intro.md) |
| **按角色路径** | [GETTING-STARTED.zh.md](GETTING-STARTED.zh.md) |
| **参与贡献** | [CONTRIBUTING.md](CONTRIBUTING.md) · [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) |

| 角色 | 从这里开始 |
|------|------------|
| 高管 / 风险负责人 | [第 1 章](chapters-zh/01-intro.md) → [第 2 章](chapters-zh/02-scope-risk-threat-model.md) → [第 14 章](chapters-zh/14-maturity-roadmap.md) |
| 安全工程师 | [第 2 章](chapters-zh/02-scope-risk-threat-model.md) → [第 6 章](chapters-zh/06-pipeline.md) → [第 12 章](chapters-zh/12-threat-control-tools-map.md) |
| ML / MLOps | [第 6 章](chapters-zh/06-pipeline.md) → [第 5 章](chapters-zh/05-model-artifact-supply-chain.md) |
| LLM / RAG / Agent | [第 7 章](chapters-zh/07-llm-rag-security.md) → [第 8 章](chapters-zh/08-agentic-ai-security.md) |
| 生产落地 | [附录 E](chapters-zh/17-appendix-e-implementation-reference.md) → [第 6 章](chapters-zh/06-pipeline.md) |

项目状态、路线图与治理：[GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [CHANGELOG.md](CHANGELOG.md) · [DCO.md](DCO.md)。

---

## 架构

高管视图生命周期（详见[第 6 章](chapters-zh/06-pipeline.md)）：

![MLSecOps 生命周期控制模型 — 从变更发起直至监控与发布决策的十个控制点](assets/diagrams/01-intro_02.png)

**覆盖范围：** 经典 ML · LLM · RAG · 托管 AI API · 智能体 · MCP · Shadow AI · 供应链 · 运行时 · SOC · 治理 · Kubernetes 模式。

---

## 下载

**最新版本：** **v2.0.0** · [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780)

| 格式 | 链接 |
|--------|------|
| **文档站点** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **Markdown** | 本仓库中的 `chapters-en/` |
| **源码包（ZIP）** | [v2.0.0 归档](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |

全部版本：[GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)。预构建的 **DOCX**（以及转换成功时的 **PDF**）与 `HANDBOOK-SHA256SUMS.txt` 会在推送新的 `v*.*.*` 发布标签时通过 [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml) 自动附带；如需历史版本（`v1.1.1`–`v1.3.0`）或自定义构建，可在本地生成 Word 版本（见下文）。

### 本地自行构建 DOCX

从 Markdown 源文件生成可打印的 Word 版本：

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

**输出：** `dist/MLSecOps-Reference-Model-v{version}.docx`（版本号读取自 [CITATION.cff](CITATION.cff)）。如有需要，可从 Word（或 Pandoc）导出 PDF。

| 选项 | 用途 |
|--------|---------|
| `--render-mermaid` | 从 `assets/diagrams/source/*.mmd` 渲染缺失的图表 PNG（使用系统 Chrome 或 Edge） |
| `--reference path/to/file.docx` | 覆盖默认的 Word 样式模板 |
| `--output path/to/file.docx` | 自定义输出路径 |
| `--skip-validate` | 跳过构建后的内容校验 |

构建过程使用 **Pandoc** 与项目 Word 模板（`scripts/templates/reference.docx`，或在首次运行时自动从 [v1.0.0 Release DOCX](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) 下载）。模板详情：[scripts/templates/README.md](scripts/templates/README.md)。维护者发布检查清单：[RELEASING.md](RELEASING.md)。

### 在本地验证 Schema、策略与静态检查

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

规则 ID（`MCP-*` / `MODEL-*`）请参见 [scripts/README.md](scripts/README.md)，准入策略用法请参见 [policies/README.md](policies/zh/README.md)。

---

## 常见问题

| 问题 | 解答 |
|----------|--------|
| **什么是 MLSecOps？** | 面向 ML/AI 生命周期的安全实践——在 DevSecOps 基础上扩展模型、数据、LLM、RAG、智能体及运行时控制。 |
| **这是 OWASP 或 NIST 的官方文档吗？** | 不是。本指南引用了这些框架，但本身是一份独立的开源指南（CC BY-SA 4.0）。 |
| **我应该从哪里开始阅读？** | [文档站点](https://mhaghighian.github.io/MLSecOps/) 或[第 1 章](chapters-zh/01-intro.md)。 |
| **如何引用本作品？** | 使用 [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) 或 [CITATION.cff](CITATION.cff)。 |

---

## 仓库结构

```text
MLSecOps/
├── chapters-en/          # Guide chapters (English, Ch. 1–16 + Appendix E + TOC)
├── assets/diagrams/      # Diagram PNGs and Mermaid source (.mmd / .svg)
├── policies/             # OPA / Conftest Policy-as-Code (Evidence Pack + k8s/)
├── schemas/              # Machine-readable Evidence Pack JSON Schema + examples
├── references/           # Complementary alignment docs (e.g. AARM)
├── releases/             # Release notes bodies & historical release index
├── scripts/              # Build, verification & zero-dep AI security scan tooling
├── tests/                # Targeted unit tests for scanner & verification checks
├── dist/                 # Local DOCX/PDF output (gitignored)
├── GETTING-STARTED.md    # Role-based reading paths
├── CITATION.cff          # Citation metadata (DOI)
├── CHANGELOG.md
└── .github/workflows/    # Pages deploy, docs CI, DCO, pip-audit, releases, artifacts
```

---

## 社区反馈

我们欢迎来自一线从业者的审阅意见。

- **错误或笔误：** [提交 Issue](https://github.com/MHaghighian/MLSecOps/issues)  
- **建议 / 讨论：** [GitHub Discussions](https://github.com/MHaghighian/MLSecOps/discussions)  
- **Pull request：** 请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)  

如果您审阅了本指南并同意署名，我们可以在**社区审阅者（Community reviewers）**下添加您的姓名（仅在征得您明确同意的情况下）。

**分享本项目：** 在 LinkedIn、技术博客、OWASP 社区讨论帖、Dev.to 或内部安全维基中添加链接，有助于更多人发现本项目，并提升 `MLSecOps`、`MLSecOps Reference Model` 和 `MLSecOps Practical Reference Guide` 的搜索可见性。

---

## 引用本作品

机器可读元数据请参见 [CITATION.cff](CITATION.cff)。

**作者：** [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.0).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```

---

## 引用的框架

- **ISO/IEC 27090:2026**（*Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*，首要 AI 安全标准）  
- ISO/IEC 42001 · ISO/IEC 23894 · ISO/IEC 27001 / 27002  
- MITRE ATLAS  
- NIST AI RMF · NIST Cyber AI Profile (IR 8596 iprd)  
- OpenSSF MLSecOps Whitepaper (2025)  
- CSA MAESTRO & CSA AARM — [AARM 对齐](references/zh/AARM-ALIGNMENT.md)（智能体运行时；补充映射）  
- OWASP AI Exchange（https://owaspai.org/ — 开放社区伴随资源及 ISO/IEC 27090 贡献方）· OWASP LLM Top 10 (2025) · OWASP Agentic / MCP · OWASP ML Top 10（草案）  
- EU AI Act

---

## 参与贡献 · 许可证

| | |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | 如何参与贡献 |
| [LICENSE](LICENSE) | CC BY-SA 4.0 |
| [SECURITY.md](SECURITY.md) | 报告本仓库中的安全问题 |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | 社区行为准则 |

如有疑问：[Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions)。
