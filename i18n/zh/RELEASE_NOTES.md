# 发布说明（Release Notes）

官方发布地址：[GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

---

## v2.0.1 — 2026-12-23

**波斯语文档全文润色重写 + README 与 CI 工作流精简** — 补丁版本，将全部 46 个波斯语（`fa`）文档文件重写为自然流畅的技术波斯语，从 EN/FA/ZH README 中移除重复的 Markdown 对比表（保留本地化对比图），并精简仓库 CI 工作流。

**DOI：** 概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（版本 DOI 将在 Zenodo 存证后更新）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) |
| 文档站点（EN / FA / ZH） | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word / PDF | 在发布标签上通过 Handbook Artifacts 工作流自动附加（或运行 `python scripts/build-docx.py --render-mermaid --lang all --pdf`） |

### 核心亮点

- **46 个波斯语文件全文润色重写：** 全面优化 `README.fa.md`、`GETTING-STARTED.fa.md`、`chapters-fa/01–17`、`TABLE-OF-CONTENTS.md`、`references/fa/`、`policies/fa/`、`schemas/fa/`、`scripts/` 与 `i18n/fa/` 的行文流畅度，完整保留所有链接、锚点与 Mermaid/代码块。
- **精简三语 README：** 移除两个重复的 Markdown 对比表格，保留本地化对比图并直接链接至 `STANDARDS-ALIGNMENT.md` 与 `AARM-ALIGNMENT.md`。
- **精简 CI 工作流：** 移除 `dco.yml` 与 `docs-check.yml` PR 门禁工作流并同步更新 `CONTRIBUTING.md` / `DCO.md`（保留 `pages.yml`、`handbook-artifacts.yml`、`release.yml` 与 `dependency-audit.yml`）。

---

## v2.0.0 — 2026-11-29

**ISO/IEC 27090:2026 主要基线 + `MLS-*` 一致性配置文件 + `in-toto` / DSSE / Witness / Archivista + 预训练（`E.1.8`）+ 静态扫描器与受控基准测试** — 将 **ISO/IEC 27090:2026** 提升为主要技术 AI 安全基线，引入带有条款级交叉映射（`OWASP AISVS v1.01 & 1.02-dev C1–C12 + Appendix C`、`CSA MAESTRO L1–L7`、`ISO/IEC 42001`、`NIST AI RMF`、`MITRE ATLAS`）的可机读验证 `MLS-*` 一致性配置文件（`Levels 1–3`，含 `MLS-AG-03`），将精细化 AISVS 控制项集成到 Schema/Rego/MCP 扫描中（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`），将 Evidence Pack 封装在 `in-toto` Statement v1 + **DSSE（`application/vnd.in-toto+json`）** 中并配套 **Witness** 与 **Archivista** 溯源工作流，新增分布式预训练与 RLHF/DPO 集群覆盖范围（`Appendix E.1.8`），并随附经过加固的 `scripts/ai_security_scan.py` 静态扫描器与确定性 `scripts/eval_benchmark.py` 基准测试。

**DOI：** 概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（版本 DOI 将在 Zenodo 存证后更新）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |
| Markdown / Schemas / Policies / References / Scripts | 本仓库中的 `chapters-en/`、`schemas/`、`policies/`、`references/`、`scripts/`、`tests/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word / PDF | 在发布标签上通过 Handbook Artifacts 工作流自动附加（或运行 `python scripts/build-docx.py --render-mermaid`） |

### 核心亮点

- **ISO/IEC 27090:2026 主要标准提升：** 将威胁、损害事件、权衡取舍（`Clauses 5–7`、`Annexes A–C`）及各章节主要对齐至 ISO/IEC 27090:2026，同时将 OWASP AI Exchange 定位为开放实施配套参考，并在 `README.md` 中新增客观的框架对比与局限性章节
- **正式一致性配置文件（`MLS-*`）与 OWASP AISVS（`v1.01` / `1.02-dev`）集成（`references/STANDARDS-ALIGNMENT.md`）：** 通过 JSON Schema 与 Rego 强制校验的 Level 1–3 控制项 ID（`MLS-CP-*`、`MLS-DT-*`、`MLS-SC-*`、`MLS-AG-01`–`03`、`MLS-RT-*`、`MLS-TR-*`），覆盖量化后复测 `C3.2.2`、RL 奖励黑客检查 `C3.5.2`、PDP 超时 Fail-Closed `C9.5.8`、已固定技能 `C9.3.10`–`14`、不可变 RAG ACL 元数据 `C8.1.2`、离群嵌入隔离 `C8.2.2`、受绑定的 MCP 启动配置 `C10.4.22`、无秘密 Elicitation `C10.4.18`、发送方约束令牌 `C10.3.5`，以及覆盖 `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`、`CSA MAESTRO (L1–L7)`、`MITRE ATLAS`、`ISO/IEC 42001` 与 `NIST AI RMF` 的条款级对照表
- **`in-toto` v1、DSSE、Witness 与 Archivista（`schemas/` + `policies/witness/` + `references/INTOTO-WITNESS-ARCHIVISTA.md`）：** `mlsecops-attestation.v1.schema.json`、`dsse-envelope.v1.schema.json`、`--emit-intoto` / `--emit-dsse`、DSSEv1 PAE 辅助函数、Base64 编码的 OPA Rego Witness 策略模板（`git`、`material`、`product`、`command-run`）以及私有 Archivista GraphQL/上传溯源模式
- **分布式预训练与对齐（`Appendix E.1.8`）：** 新增 `Pretraining-Distributed` 范围与 `trainingClusterConfig`，强制实施集合通信网络隔离（`NCCL`/`RoCE`）、工作节点证明（attestation）、已签名中间检查点、RLHF/DPO 偏好数据溯源、梯度裁剪、奖励模型黑客验证以及 SFT 到 DPO 的验证门禁
- **深化的静态扫描器、K8s/Rego 门禁与受控基准测试（`scripts/eval_benchmark.py`）：** Pickle VM 栈/备忘录反汇编（`CVE-2025-10157`）、ZIP 差异/CRC 检查（`CVE-2025-1945`/`CVE-2025-10156`）、有界 GGUF KV SSTI（`CVE-2024-34359`）、varint ONNX 路径遍历（`CVE-2024-5187`）、Unicode/NFKC/SSRF/MCP09/`$ref`/深度/Elicitation 检查（`MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`）、加固版 `policies/k8s/inference_workload.rego`，以及可复现的受控评估（`12/12` 召回率、`0/6` 误报率、`7/7` 策略准确率）
- **多语言版本（波斯语 + 简体中文）：** 完整无损的 `chapters-fa/` / `chapters-zh/` 手册、`README.fa.md` / `README.zh.md`、`i18n/` 项目文档，以及多语言 MkDocs GitHub Pages（默认英文）

---

## v1.4.0 — 2026-11-25

**参考模型定位 + 策略即代码 + Evidence Pack Schema + 静态扫描器** — 将项目定位为独立的 **MLSecOps Reference Model & Practical Guide**，新增 CycloneDX 1.6/1.7 Evidence Pack Schema（`schemas/`）、OPA/Conftest 策略（`policies/` + `policies/k8s/`）、零依赖静态 MCP/模型头扫描器（`scripts/ai_security_scan.py` + `tests/`），补充向量数据库备份/快照撤销与 Docker Model Runner（`E.1.7`）文档，自动化 CI Schema/Conftest/QA 验证与 DOCX/PDF 发布产物构建，并对齐全仓库的文档、链接与图表。

**DOI：** 概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（版本 DOI 将在 Zenodo 存证后更新）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.4.0.zip) |
| Markdown / Schemas / Policies / Scripts | 本仓库中的 `chapters-en/`、`schemas/`、`policies/`、`scripts/`、`tests/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word / PDF | 在发布标签上通过 Handbook Artifacts 工作流自动附加（或运行 `python scripts/build-docx.py --render-mermaid`） |

### 核心亮点

- **参考模型定位：** 在 `README.md`、`GETTING-STARTED.md`、`GOVERNANCE.md`、`DESIGN.md`、`SECURITY.md`、`CITATION.cff`、`mkdocs.yml` 及第 1–17 章中统一框架定位与 `Operational & scope notes`（移除超出范围的 `promotion/`；将 Search Console 资源移至 `.github/seo/`）
- **机器可读的 Evidence Pack（`schemas/`）：** Draft 2020-12 JSON Schema（`CycloneDX 1.6`/`1.7`、区分 `Managed-API` 与自托管/`Agentic-MCP` 的条件约束、`dataProvenance`、`localRunnerConfig`、`runtimeTelemetry`）+ `Agentic-MCP` 与 `Managed-API` 示例包
- **可执行 OPA/Conftest 策略即代码（`policies/`）：** 失效关闭规则（`CP4`/`CP7`/`CP8`/`CP9` SHA-256 摘要绑定、量化 `agentMisalignmentScore`/`redTeamPhasesCompleted`、CycloneDX 组件哈希、`MCP09`/SSRF/明文/`ASI02`/`ASI06`/`ASI07` `delegationDepthMax`）+ 经 `conftest verify` 验证的 Kubernetes 推理工作负载与 `Service` 加固策略（`policies/k8s/`）
- **零依赖静态 MCP 与模型扫描器（`scripts/ai_security_scan.py` + `tests/`）：** 保留 ZWNJ 的 Unicode/Bidi 与 NFKC 扫描、MCP 工具投毒、未固定运行器（`npx`/`uvx`/`bunx`/`pnpx`/`pipx`/`docker`）、规范 `tools/list` SHA-256 固定、VM 栈+备忘录 `pickletools` 反汇编（`CVE-2025-10157`）、ZIP 多态/LFH 差异/CRC-32 异常（`CVE-2025-1945`/`CVE-2025-10156`）、有界 GGUF KV 遍历（`CVE-2024-34359`）、varint ONNX 路径遍历（`CVE-2024-5187`）、NumPy `.npy` 对象数组以及 Safetensors 偏移完整性校验
- **技术覆盖更新：** 向量数据库备份/快照撤销（第 4 章/第 7 章）、Docker Model Runner OCI 架构卡（`Ch.5` / `E.1.7` / `Ch.12` / `Ch.16`）、`E.4` YAML↔JSON 映射，以及图表/链接/深色模式 Mermaid 严格模式修复
- **CI 与发布完整性：** `docs-check.yml` 中集成 SHA-256 固定版本的 Conftest（`v0.71.1`）、Schema 检查与 `scripts/verify_repo.py`，`pip-audit` 依赖审计，草稿安全的 `handbook-artifacts.yml`，以及扩展后的 `generate_release_manifest.py`

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.3.0 — 2026-10-22

**NIST Cyber AI Profile + 完整性增强** — 跨治理、供应链、NHI、SOC/IR 映射 NIST IR 8596 (iprd) 中的 Secure 主题；规范化发布门禁措辞（CP 4/7/8 + 完整性 CP9）；达成 OpenSSF Passing / baseline-2；禁用 Dependabot。

**DOI：** 概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（版本 DOI 将在 Zenodo 存证后更新）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.3.0.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- 在第 5 / 8 / 10 / 11 / 15 章中映射 NIST IR 8596 Cyber AI Profile (Secure) 节选内容
- 在 CP 4、7、8 处进行发布决策；在 CP 9 处设置独立的强制性完整性检查点
- Getting Started 术语 + 角色路径；Level 1 与 Level 2+ 基线拆分；E.2 顺序修正 + 已填充的 Evidence Pack 示例
- 澄清 NeMo Guardrails、Llama Guard 与 Hub LlamaGuard7B 的区别（第 12 章）
- OpenSSF Best Practices Passing + baseline-2；移除 Dependabot

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.2.1 — 2026-08-15

**图表恢复** — 从 `assets/diagrams/source/*.mmd` 恢复内联 Mermaid 代码块并保留 PNG 回退图（共 29 张图表）；在 MkDocs GitHub Pages 上启用 Mermaid 渲染。附录 E `_10`–`_21` 保持以 SVG/PNG 为主。

**DOI：** [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241) · 概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（始终解析至最新版本）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.1.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- 从 `assets/diagrams/source/*.mmd` 恢复 29 张内联 Mermaid 图表
- 每张图表下方保留 PNG，确保在 GitHub/Word 中可靠显示
- MkDocs Pages Mermaid 渲染（`mermaid@10` + 初始化脚本）
- 附录 E 示例 A–D `_10`–`_21` 保持以 SVG/PNG 为主

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.2.0 — 2026-08-15

**示例 C 安全设计加固** — 借助经调研验证的控制措施（网关 authZ、前缀缓存信任边界、失效关闭准入控制、MIG/MPS/LeftoverLocals 精确表述）深化附录 E 自托管推理服务平台，并重新生成相关图表。

**DOI：** [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726) · [record](https://zenodo.org/records/21946726)（概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) 始终解析至最新版本）

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.0.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- 示例 C：调用方→引擎 authN + 网关 authZ；引擎密钥 ≠ 租户 PEP
- 前缀缓存：网关覆写的**稳定** `cache_salt`（vLLM ≥ 0.9.0 / CVE-2025-46570）；省略盐值 ⇒ 全局共享
- Safetensors 白名单；针对旧格式文件使用 ModelScan；失效关闭的 Kyverno + HA
- MIG K8s 与 VM 措辞区分；MPS 不提供隔离；LeftoverLocals NVIDIA 细微差异
- 重新生成示例 C 图表 `_16`–`_18`

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.1.3 — 2026-07-26

**KV Cache 安全** — 第 7 章新增推理 KV 隐私章节（直接重构 vs 侧信道）、`CAG` 以及新兴的 KV-Cloak 类控制措施；文档站点添加维护者站点 [mhsec.me](https://mhsec.me)。

**DOI：** [10.5281/zenodo.21611010](https://doi.org/10.5281/zenodo.21611010) · [record](https://zenodo.org/records/21611010)

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.3.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- KV Cache 入门 + 威胁类别（直接重构 / PromptPeek）+ 控制成熟度表
- 将 `CAG` 视为持久敏感 KV；基线 = 租户隔离 + 清理机制
- 文档社交/主页链接至 mhsec.me

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.1.2 — 2026-07-25

**安全设计 + 提示词注入防御架构** — L0–L3 设计级提示词注入防御；第 1/4/7/8 章默认安全设计（[PR #5](https://github.com/MHaghighian/MLSecOps/pull/5)）；工具成熟度标签；账号更名后的 Pages/站点地图域名修复。

**DOI：** [10.5281/zenodo.21575124](https://doi.org/10.5281/zenodo.21575124) · [record](https://zenodo.org/records/21575124)

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.2.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- 安全设计：假设注入必然发生、模型外授权、凭证隔离、租户内向量库 RLS、零外泄渲染（EchoLeak / `CVE-2025-32711`）、委托/NHI 智能体身份
- 提示词注入防御 L0–L3（过滤器 → 双 LLM / CaMeL / IFC 类模式）
- 第 11–12 章中的工具成熟度标签（`Mature` / `Emerging` / `Research/Lab`）
- GitHub Pages URL 指向 `mhaghighian.github.io`

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.1.1 — 2026-07-16

**社区评审 + Issue #1 格式恢复** — 合并来自 [PR #3](https://github.com/MHaghighian/MLSecOps/pull/3) 的引用与内容修正；恢复按节划分的 `References / Source mapping` 区块；Release 不再附加 PDF/DOCX。

**DOI：** [10.5281/zenodo.21399100](https://doi.org/10.5281/zenodo.21399100) · [record](https://zenodo.org/records/21399100)

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.1.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| Word（可选） | `python scripts/build-docx.py --render-mermaid` |

### 核心亮点

- 恢复 Issue #1 `### References / Source mapping` 区块（保留 PR #3 中修正后的 ID）
- 社区评审：ATLAS/OWASP 引用修正、范围与 Evidence Pack 澄清
- 新增 AARM 对齐页面；从公开站点移除 GUIDE-SUMMARY
- 发布仅提供源码 + 文档站点（不提供预构建 PDF/DOCX）

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.1.0 — 2026-07-11

**DOI：** [10.5281/zenodo.21302157](https://doi.org/10.5281/zenodo.21302157) · [record](https://zenodo.org/records/21302157)

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.0.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |

### 核心亮点

- **可追溯性规范**（第 15 章）— 四类内容：框架标准、实施指南、作者观点、新兴/研究性内容
- 为第 1–17 章中的每个主要章节（`##`）添加 **`References / Source mapping`**
- **OWASP AI Exchange** — 在主题对齐处提供互补分类法与永久链接（非完整复制）
- **第 1 章** — 读者价值主张、指南概览、Exchange 定位
- **MITRE ATLAS** 映射审计及附录 B 同步
- **第 13 章** — 在 LangChain 反序列化案例研究中补充 CVE-2025-68664

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。

---

## v1.0.1 — 2026-07-05

**Zenodo 归档发布** — 指南内容与 v1.0.0 完全一致。

**DOI：** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781) · [Zenodo record](https://zenodo.org/records/21206781)

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.1.zip) |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |

---

## v1.0.0 — 2026-07-05

**MLSecOps Practical Reference Guide** — 首个稳定版本发布。

### 下载

| 格式 | 链接 |
|--------|------|
| 源码（ZIP） | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.0.zip) — 由 GitHub 自动生成 |
| Markdown | 本仓库中的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |

历史说明：v1.0.0 曾同时发布可选的 DOCX/PDF 资源；从 **v1.1.1** 起，可打印版本可通过 `scripts/build-docx.py` 在本地构建。

### 核心亮点

- 十个生命周期**控制点（control points）**与**发布决策（release decision）**模型（第 6 章）
- LLM、RAG、Agent、MCP、Shadow AI、SOC 与治理（第 7–11 章）
- 威胁 / 控制 / 工具映射（第 12 章）
- 案例研究与成熟度路线图（第 13–14 章）
- 生产检查清单与附录（第 15 章）
- Kubernetes 部署参考（第 16 章）
- **附录 E：** 实施参考 — 架构卡、模板、操作剧本

### 引用

请参阅 [CITATION.cff](../../CITATION.cff) 或 [README.md](../../README.zh.md) 中的 **Cite this work** 章节。

完整变更历史：[CHANGELOG.md](CHANGELOG.md)。
