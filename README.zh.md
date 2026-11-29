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

## 与 ISO/IEC 27090:2026、OWASP、OpenSSF、NIST、CSA 与 Google SAIF 的对比

本仓库**并非**为了取代国际标准或商业安全工具。凡是国际标准与社区分类法在 AI 网络安全威胁与缓解措施上存在交集之处，本指南均以 **`ISO/IEC 27090:2026`** 作为**首要标准基线**（并将曾向 ISO/IEC 27090 贡献开放内容的 `OWASP AI Exchange` 及各专题清单作为开放实施伴随参考）。下表坦诚对比了本参考模型在哪些方面增加了工程操作深度，以及外部标准在哪些方面处于领先地位。

| 框架 / 标准 | 其核心优势 | 本项目在工程可操作性上的补充 | 外部框架领先的方面 |
|---|---|---|---|
| **ISO/IEC 27090:2026** *（首要 AI 安全标准）* | 已发布的 ISO/IEC JTC 1/SC 27 指导性标准，覆盖 AI 特有的安全受损情形（`Clause 6.2–6.11`：数据/直接投毒、规避、成员推理、窃取外泄、逆向反演、敏感输出、提示词/输出注入、AI 溯源）、缓解权衡（`Clause 7`）及生命周期/联邦附录（`Annex A–C`） | 映射 `Clause 5–7` 与 `Annexes A–C`，将关键控制落地为可执行发布门禁（`CP 4, 7, 8`），将 `CP 8` 审批绑定至 `CP 9` 准入，明确 `Managed-API`、`Pretraining-Distributed`（`E.1.8`）、`KV Cache` 与 `MCP09` 规则，并提供 `MLS-*` 一致性 + `in-toto` v1 / DSSE JSON Schema + Rego 示例 | 支持 `ISO/IEC 27001`/`42001` 风险处置与合规对齐（如 EU AI Act Art. 15）的正式 ISO/IEC 国际共识权威性 |
| **OWASP AI Exchange 与 LLM / Agentic / MCP Top 10** | 开源（CC0/FLOSS）威胁/控制百科全书（ISO/IEC 27090 的重要贡献方）、风险排序（`LLM01–10`、`MCP01–10`、`ASI`）与日常测试指导 | 将开放威胁清单串联至 CI 发布门禁（`CP 4, 7, 8 ↔ CP 9`），并提供可运行的 `Evidence Pack` JSON + Conftest Rego 规则 | 广泛的开放社区百科、面向特定领域的 `MCP01–10` / `ASI` 检查清单以及快速的社区迭代更新 |
| **OWASP AISVS（`v1.01` 与 `1.02-dev`）** | 面向 AI 应用与代码生成智能体安全测试的精细化验证域（`C1–C12` + `Appendix C`）及分粒度 L1–L3 要求 | 将全部十二个 `AISVS` 域（`C1–C12`）与 `Appendix C`、`MLS-*` L1–L3 一致性控制（`C3.2.2`、`C3.5.2`、`C8.1.2`、`C8.2.2`、`C9.3.10–14`、`C9.5.8`、`C10.4.13–22`）及静态 Schema 检查（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`）直接映射至 CI/部署准入（`CP 4/7/8 ↔ CP 9`），配套 Rego 规则与受控基准测试（[标准对齐](references/zh/STANDARDS-ALIGNMENT.md)） | 上游 OWASP 验证规范在数百项精细化 L1–L3 测试条目上的覆盖广度 |
| **OWASP MLSVS 与 LLMSVS** *（孵化期验证项目）* | 分别面向经典 ML 系统信任度与采购基线的 `MLSVS`（`2023` 年 OWASP 孵化项目章程）及面向 LLM 应用的 `LLMSVS` 验证项目 | 在当前 `MLSVS` 仅停留在项目章程概览而缺乏可运行 Schema 或策略门禁的领域，提供持续维护、可执行且覆盖 ML/LLM/智能体/预训练全生命周期的控制体系（`MLS-*` L1–L3 JSON Schema、OPA/Conftest 门禁、`in-toto` v1 / DSSE 与 `ai_security_scan.py`） | OWASP 基金会官方项目品牌影响力，配合 `AISVS` 适用于 ASVS 风格的采购合规问卷对齐 |
| **OpenSSF *Visualizing Secure MLOps* (2025)** | 以 `Sigstore`/`SLSA` 供应链工具为锚点的权威 9 阶段 MLOps 生命周期图谱与威胁/控制矩阵 | 将阻断式发布决策（`CP 4/7/8`）与完整性检查点（`CP 9`）分离，补充 `in-toto` Statement v1 + `DSSE` 封装、`Witness` 步骤策略与 `Archivista` 图谱模式、`Managed-API` 快照、LLM `KV Cache` 隔离、`MCP09`、`Pretraining-Distributed`（`E.1.8`）及 Conftest 测试夹具 | Linux Foundation 治理、深度 `SLSA`/`Sigstore` 生态集成与多厂商支持 |
| **CSA MAESTRO 与 AARM** | 专用的 7 层智能体威胁建模（`MAESTRO` `L1–L7`）与运行时动作授权规范（`AARM` `R1–R9`） | 将全部 7 层 `MAESTRO`（`L1–L7`）与 `AARM` `R1–R9`（[AARM](references/zh/AARM-ALIGNMENT.md) · [标准](references/zh/STANDARDS-ALIGNMENT.md)）交叉映射至同一套覆盖数据到 SOC 的完整生命周期（`CP 1–10`）并提供 Rego 强制执行 | 深入的多智能体威胁建模方法论与专用运行时执行规范（`aarm.dev`） |
| **Google SAIF** | 简明扼要的 6 支柱高管级企业平台 AI 安全框架 | 将原则转化为具体的流水线控制点、Kubernetes 推理服务规则（[`policies/k8s/`](policies/zh/k8s-README.md)）、SOC 操作手册（`E.5`）与 Evidence Pack Schema | 依托超大规模云服务商一线运营经验的高管/云战略清晰度 |
| **MITRE ATLAS** | 权威对抗 TTP 矩阵（`AML.T*`）与真实 AI 安全事件案例库 | 将 ATLAS 技术直接映射至 CI 门禁、SIEM 检测规则（第 10 章）、`MLS-*` 一致性控制与发布阈值（第 6/12 章） | 规范化的攻击者技术知识库与事件威胁情报（CTI）策展 |
| **NIST AI RMF / IR 8596 与 ISO/IEC 42001 / 23894** | 组织级风险治理（`AI RMF`）、CSF 2.0 对齐（`IR 8596`）与可审计的 AI 管理体系（`42001`） | 将 `ISO 42001 Clauses 4–10` 与 `NIST AI RMF` 功能直接桥接至技术层 `CP 1–10` 控制、SOC 遥测及 `in-toto` v1 / `DSSE` `Evidence Pack` 凭据（[标准对齐](references/zh/STANDARDS-ALIGNMENT.md)） | 法规合规、法律适用范围（如 EU AI Act）、非安全类 AI 风险（公平性、社会危害）与正式认证 |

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
