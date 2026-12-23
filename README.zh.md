# 🛡️ MLSecOps 参考模型与实践指南

> **🌐 语言:** [English (Default)](README.md) · [فارسی (Persian)](README.fa.md) · **中文 (简体)**

[![Status](https://img.shields.io/badge/status-stable-2563eb?style=flat-square)](i18n/zh/CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.1-475569?style=flat-square)](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-online-0ea5e9?style=flat-square)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-16a34a?style=flat-square)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**一套开源、可执行的工程手册，覆盖 AI、ML、LLM、RAG、智能体 AI、MCP 与分布式训练系统的全生命周期安全。**

传统 DevSecOps 难以完整覆盖训练数据、模型产物、非确定性 LLM/智能体行为以及运行时溯源。本指南无需替换您现有的 CI/CD 或 MLOps 平台，直接补充一套连续的 **10 点生命周期控制模型（`CP 1–10`）**、机器可读的 **Evidence Pack JSON Schema**、**OPA/Conftest 准入策略**以及 **Secure-by-Design** 蓝图——主要对齐 **`ISO/IEC 27090:2026`**。

> **ℹ️ 独立社区项目：** 本仓库是一套独立的开源参考模型与实践指南，既非商业产品手册，也非 OWASP、NIST 或 ISO 官方标准。

| | |
|---|---|
| 📖 **在线阅读** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *（推荐——支持搜索、目录与三语切换）* |
| 🏷️ **最新版本** | [v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) · [EN / FA / ZH DOCX & PDF](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) |
| ✍️ **作者** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) · [mhsec.me](https://mhsec.me) |
| 📚 **引用（DOI）** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) · [CITATION.cff](CITATION.cff) |
| ✅ **质量保障** | [OpenSSF Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## ✨ 核心内容

面向需要**可执行控制**而非纯文字清单的**安全工程师、ML/MLOps 团队、架构师与风险负责人**：

1. **🔄 生命周期控制模型（`CP 1–10`）** — 从变更发起贯穿训练、发布、运行时监控与 SOC 的连续控制主线。
2. **🚦 摘要绑定的发布门禁（`CP 4 / 7 / 8 ↔ CP 9`）** — 在 CP 4、7、8 设置阻断式发布决策（Level 2+ 下 CP 7 启用阻断），并在部署准入（CP 9）严格校验 CP 8 摘要以消除 TOCTOU 间隙。
3. **🧩 可执行证据与一致性规范** — Draft 2020-12 **`Evidence Pack`** Schema（[`schemas/`](schemas/zh/README.md)）、**`in-toto` v1 + DSSE + Witness / Archivista** 溯源模板（[指南](references/zh/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/zh/witness-README.md)）、`MLS-*` 一致性配置文件（`Levels 1–3`）、OPA/Conftest 与 Kubernetes 策略（[`policies/`](policies/zh/README.md)），以及零依赖静态扫描器（[`scripts/`](scripts/README.md)）。
4. **🏗️ 实施参考（[附录 E](chapters-zh/17-appendix-e-implementation-reference.md)）** — 架构卡片、决策矩阵、Playbook、`E.1.8` 分布式预训练（`DDP`/`FSDP`/`RLHF`/`DPO`）、`E.1.7` Docker Model Runner 及端到端 **Secure-by-Design** 蓝图（`E.7`）。

![MLSecOps 生命周期控制模型 — 从变更发起直至监控与发布决策的十个控制点](assets/diagrams/01-intro_02.png)

### 主题覆盖图谱

| 领域 | 范围与核心章节 |
|---|---|
| 🎯 **威胁建模与范围** | 风险分级、经典与自主 AI 威胁 · [第 1 章](chapters-zh/01-intro.md) · [第 2 章](chapters-zh/02-scope-risk-threat-model.md) |
| 🔐 **数据安全与隐私** | 训练数据完整性、PII、增强数据机密性、向量数据库备份吊销 |
| 📦 **AI / ML 供应链** | 模型产物格式、溯源、签名、Pickle/GGUF/ONNX 检查 · [第 5 章](chapters-zh/05-model-artifact-supply-chain.md) |
| ⚙️ **流水线与发布门禁** | 十个控制点、Evidence Pack、CI/CD 强制执行 · [第 6 章](chapters-zh/06-pipeline.md) |
| 💬 **LLM 与 RAG 安全** | AI 网关、护栏、提示词注入、检索 ACL、KV Cache 隔离 · [第 7 章](chapters-zh/07-llm-rag-security.md) |
| 🤖 **智能体 AI 与 MCP** | 工具策略、意图门禁、`MCP09` Schema 固定、受限执行 · [第 8 章](chapters-zh/08-agentic-ai-security.md) |
| 📡 **运行时、SOC 与映射** | 遥测、检测、事件响应、威胁/控制/工具映射表 · [第 12 章](chapters-zh/12-threat-control-tools-map.md) |
| 🏛️ **治理与 Kubernetes** | 成熟度路线图、`vLLM`/K8s 工作负载加固、合规证据 · [第 14 章](chapters-zh/14-maturity-roadmap.md) · [第 16 章](chapters-zh/16-kubernetes-deployment-reference.md) |

> 设计理念详见[第 1 章 — 本指南超越 ISO/IEC 27090、OWASP、OpenSSF 与 NIST 的增量价值](chapters-zh/01-intro.md#本指南在-isoiec-27090owaspopenssf-和-nist-之外增加了什么)。

---

## 🚀 开始阅读

初次访问？请先阅读[**快速上手**](GETTING-STARTED.zh.md)（术语与学习路径），或直接浏览[**完整目录**](chapters-zh/TABLE-OF-CONTENTS.md)。

| 角色 | 推荐路径 |
|---|---|
| 👔 **高管 / 风险负责人** | [第 1 章](chapters-zh/01-intro.md) → [第 2 章](chapters-zh/02-scope-risk-threat-model.md) → [第 14 章](chapters-zh/14-maturity-roadmap.md) |
| 🛡️ **安全工程师** | [第 2 章](chapters-zh/02-scope-risk-threat-model.md) → [第 6 章](chapters-zh/06-pipeline.md) → [第 12 章](chapters-zh/12-threat-control-tools-map.md) |
| ⚙️ **ML / MLOps 工程师** | [第 6 章](chapters-zh/06-pipeline.md) → [第 5 章](chapters-zh/05-model-artifact-supply-chain.md) |
| 🤖 **LLM / RAG / Agent 开发者** | [第 7 章](chapters-zh/07-llm-rag-security.md) → [第 8 章](chapters-zh/08-agentic-ai-security.md) |
| 🏗️ **生产落地** | [附录 E](chapters-zh/17-appendix-e-implementation-reference.md) → [第 6 章](chapters-zh/06-pipeline.md) → [第 16 章](chapters-zh/16-kubernetes-deployment-reference.md) |

---

## 🧭 标准对齐

本指南**立足于**权威国际标准与社区目录之上，而非取代它们。在存在交集之处，优先以 **`ISO/IEC 27090:2026`** 作为主要技术基线，并交叉映射至 **`OWASP`**、**`MITRE ATLAS`**、**`CSA MAESTRO / AARM`**、**`OpenSSF`**、**`NIST`**、**`ISO/IEC 42001`** 与 **`EU AI Act`**。

![MLSecOps 参考模型与实践指南 — 互补性技术全景对比](assets/diagrams/standards-comparison-zh.png)

**详细映射与基准证据：** [标准对齐](references/zh/STANDARDS-ALIGNMENT.md) · [CSA AARM 对齐](references/zh/AARM-ALIGNMENT.md) · [in-toto / Witness / Archivista](references/zh/INTOTO-WITNESS-ARCHIVISTA.md) · [受控评估基准](references/zh/EVALUATION-BENCHMARK.md) · [ISO/IEC 27090 条款交叉引用](chapters-zh/15-conclusion-appendix.md#附录isoiec-270902026-条款交叉引用)

<details>
<summary><b>⚖️ 坦诚的优势与已知局限</b></summary>

**优势所在：**
- 将 `CP 4 / 7 / 8 ↔ CP 9` 转化为基于 JSON Schema 与 OPA/Conftest 的可执行 CI/CD 契约。
- 提供规范化 `in-toto` v1 + DSSE 封装、Witness 策略及私有 Archivista 溯源存储模式。
- 覆盖现代 AI 全栈：经典 ML、`Managed-API`、分布式预训练（`DDP`/`FSDP`/`RLHF`/`DPO`）、`KV Cache` 隔离、向量数据库备份吊销、Docker Model Runner 与 `MCP09` 固定校验。

**已知局限：**
- **独立开源项目：** 无标准组织共识背书，不可作为正式 ISO/OWASP 认证依据。
- **受控基准而非现场遥测：** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) 基于合成 CVE 类夹具（`12/12` recall、`0/6` FPR、`7/7` 策略准确率），内置检查是 `ModelScan`、`Garak`、`Promptfoo`、`Kyverno`、`Gitleaks` 等生产工具的补充而非替代。
- **版权与映射深度：** 从不复现 ISO/IEC 原文条款；Google SAIF / NIST AI 600-1 为高层主题桥接。
- **硬件芯片制造不在范围内：** `E.1.8` 覆盖自管理 GPU 集群安全，不涉及云厂商定制芯片制造。

</details>

**引用框架：** `ISO/IEC 27090:2026` · `ISO/IEC 42001` · `ISO/IEC 23894` · `ISO/IEC 27001/27002` · `MITRE ATLAS` · `NIST AI RMF` & `IR 8596` · `OpenSSF Secure MLOps (2025)` · `CSA MAESTRO` & `AARM` · [`OWASP AI Exchange`](https://owaspai.org/), `LLM Top 10 (2025)`, `AISVS (C1–C12)`, `Agentic / MCP`, `ML Top 10` · `EU AI Act`

---

## 📥 下载与发布产物

最新稳定版本：**[v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)** · 全部版本：[GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

| 版本 / 资产 | 链接 |
|---|---|
| 🌐 **文档站点** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *（EN / FA / ZH）* |
| 🇨🇳 **中文手册（简体）** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.pdf) · `chapters-zh/` |
| 🇬🇧 **英文手册（English）** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.pdf) · `chapters-en/` |
| 🇮🇷 **波斯语手册（فارسی）** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.pdf) · `chapters-fa/` |
| 📦 **源码与完整性校验** | [`v2.0.1 ZIP`](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) · [`SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS) · [`Sigstore 签名`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS.sigstore.json) · [`HANDBOOK-SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/HANDBOOK-SHA256SUMS.txt) |

推送 `v*.*.*` 标签时，DOCX/PDF 与校验清单将由 [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml) 自动构建上传。Sigstore 签名验证请见 [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md)。

---

## 🧪 本地验证与构建

在本地验证 Schema、Rego 策略、扫描器基准以及完整的 EN/FA/ZH MkDocs 站点：

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

<details>
<summary><b>📄 从 Markdown 本地构建 DOCX</b></summary>

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

输出文件：`dist/MLSecOps-Reference-Model-v{version}.docx`（版本号读取自 [CITATION.cff](CITATION.cff)）。支持 `--render-mermaid`、`--reference`、`--output` 与 `--skip-validate`。基于 **Pandoc** 与 `scripts/templates/reference.docx`（详见 [scripts/templates/README.md](scripts/templates/README.md) · [RELEASING.md](RELEASING.md)）。

</details>

扫描器规则 ID（`MCP-*` / `MODEL-*`）：[scripts/README.md](scripts/README.md) · 策略说明：[policies/zh/README.md](policies/zh/README.md)。

---

## 🗂️ 仓库结构

```text
MLSecOps/
├── chapters-zh/          # 简体中文手册（第 1–16 章、附录 E、目录）
├── chapters-en/          # 英文手册（English）
├── chapters-fa/          # 波斯语手册（فارسی）
├── i18n/                 # 本地化项目文档（fa/, zh/）
├── assets/diagrams/      # 本地化 PNG 图表与 Mermaid 源码（.mmd/.svg）
├── schemas/              # Evidence Pack、in-toto v1 与 DSSE JSON Schema 及示例
├── policies/             # OPA/Conftest 策略（Evidence Pack, k8s/, witness/）
├── references/           # 标准对齐、AARM、in-toto/Witness 与基准文档
├── releases/             # 发布说明正文与历史索引
├── scripts/              # 构建、校验与零依赖 AI 安全扫描工具
├── tests/                # 扫描器与校验逻辑单元测试
├── GETTING-STARTED*.md   # 按角色阅读路径（EN / FA / ZH）
├── CITATION.cff          # 机器可读引用元数据（DOI）
├── CHANGELOG.md          # 完整版本变更记录
└── .github/workflows/    # pages, handbook-artifacts, release, dependency-audit
```

---

## ❓ 常见问题

| 问题 | 解答 |
|---|---|
| **什么是 MLSecOps？** | 面向 AI/ML 全生命周期的安全实践——将 DevSecOps 扩展至数据、模型、LLM、RAG、智能体与运行时。 |
| **这是 OWASP、NIST 或 ISO 官方标准吗？** | 不是。本指南与上述框架交叉映射，但本身为独立开源作品（`CC BY-SA 4.0`）。 |
| **我应该从哪里开始？** | [文档站点](https://mhaghighian.github.io/MLSecOps/)、[快速上手](GETTING-STARTED.zh.md)或[第 1 章](chapters-zh/01-intro.md)。 |
| **如何引用本作品？** | 使用 [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) 或 [CITATION.cff](CITATION.cff)。 |

---

## 🤝 社区、引用与许可证

- **反馈与贡献：** [提交 Issue](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) · [CONTRIBUTING.md](CONTRIBUTING.md)
- **治理与政策：** [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [DCO.md](DCO.md) · [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [CHANGELOG.md](CHANGELOG.md)
- **许可证：** [CC BY-SA 4.0](LICENSE)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.1).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```
