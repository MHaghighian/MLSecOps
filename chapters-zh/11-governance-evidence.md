# 第 11 章：治理、合规与证据包（Evidence Pack）

## MLSecOps 中的治理

治理（Governance）意味着与模型、数据、风险和发布相关的决策具有可解释性、可追溯性和可审计性。在 AI 系统中，缺乏治理会导致团队无法解释模型是如何构建的、为何被发布，以及在发生安全事件时应当调查哪些内容。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern（治理）
- ISO/IEC 42001：AI 管理体系
- OWASP AI Exchange：[治理控制（Governance controls）](https://owaspai.org/go/governancecontrols/)

## 影子 AI 治理

**影子 AI（Shadow AI）**是指**未经 IT/安全团队批准、缺乏监控或未纳入合同保障范围**而使用 AI 工具（如 ChatGPT、Claude、Copilot、浏览器扩展、个人 API 密钥或嵌入式 SaaS AI 功能）的行为。它与传统的影子 IT（Shadow IT）有所不同：其风险不仅在于未经授权的基础设施，更在于**提示词中的数据**、**未经审计的模型输出**，以及**已获批 SaaS 内部自带的供应链功能**（如 Notion AI、Slack AI 以及绑定个人席位的 M365 Copilot）。

> **现场现实：** 行业调查普遍显示，员工采用 AI 的速度远超正式 AI 安全政策的覆盖进度。应将影子 AI 视为**治理 + 数据外泄**问题，而不只是单纯依靠封锁来解决的问题。

### 为何影子 AI 对 MLSecOps 至关重要

| 风险 | 示例 | 框架映射 |
|---|---|---|
| 受监管数据进入消费级 LLM | 将 PII/PHI/源代码粘贴至个人版 ChatGPT | GDPR、HIPAA、《欧盟人工智能法案》（EU AI Act）AI 素养要求（第 4 条） |
| 缺乏 DPA / 供应商审查 | 消费级工具处理客户数据 | SOC 2 CC9、ISO 42001 供应商控制 |
| 未受监控的智能体插件 | IDE 扩展携带代码库上下文调用外部模型 | OWASP `LLM03` 供应链、`LLM02` 敏感信息泄露 |
| 代码中的个人 API 密钥 | 开发者将密钥留在触及生产数据的 Notebook 中 | 第 6 章控制点 3（CP 3）密钥审查 + 影子密钥发现 |
| 已获批 SaaS 中的嵌入式 AI | 个人 M365 与企业租户上的 Copilot 混用 | CASB/SSPM 盲区 —— 流量看似“已获批” |

**已记录模式：** 三星在内部数据被粘贴至 ChatGPT 后限制了生成式 AI 工具的使用（2023 年）。参见[第 13 章 —— 影子 LLM 使用](13-case-studies.md#影子-llm-使用与数据边界-已记录事件)。

### 影子 AI 与合规 MLSecOps 路径对比

```mermaid
flowchart LR
    subgraph shadow [Shadow AI — ungoverned]
        U1[Personal ChatGPT]
        U2[Browser extension]
        U3[Personal API key]
    end
    subgraph sanctioned [Sanctioned MLSecOps]
        GW[Enterprise AI Gateway]
        GW --> Policy[Policy + DLP]
        Policy --> LLM[Approved model tenant]
        GW --> EP[Evidence Pack / audit log]
    end
    User[Employee] --> shadow
    User --> sanctioned
```

![](../assets/diagrams/11-governance-evidence_01.png)

*图 - 未受治理的影子 AI 工具与具备网关和 DLP 控制的合规 MLSecOps 路径之间的数据流对比。*

MLSecOps 生命周期控制（第 6 章）**无法**保护发送至影子工具的数据。影子 AI 控制是一条**并行防线**：涵盖资产发现、可接受使用政策、企业网关以及 DLP。

### 五层检测技术栈

基于企业治理实践模式（[CTAIO 影子 AI 指南](https://ctaio.dev/en/ai-security/shadow-ai/)、[systemprompt.io 治理指南](https://systemprompt.io/guides/shadow-ai-governance)、[Proofpoint 影子 AI 参考资料](https://www.proofpoint.com/us/threat-reference/shadow-ai)）：

| 层级 | 捕获内容 | 工具示例 |
|---|---|---|
| L1 — 网络 / CASB | 发往 `api.openai.com`、Claude、Gemini 等的流量；企业与个人 OAuth 租户区分 | Netskope、Zscaler、Prisma Access、Cloudflare SWG |
| L2 — SaaS / SSPM | 已获批应用内部的 AI 功能（Notion AI、Slack AI、Salesforce Einstein） | CASB、SSPM（Obsidian、Valence 等） |
| L3 — 终端 / 浏览器 | 扩展程序、桌面应用、剪贴板 → AI 上传行为 | EDR、浏览器扩展清单、终端 DLP |
| L4 — 开发环境 | 个人 Copilot 席位、IDE 中的 API 密钥、包含 `OPENAI_API_KEY` 的 `.env` 文件 | Gitleaks、密钥扫描（第 12 章）、内部开发者调研 |
| L5 — AI 网关（合规路径） | 所有已获批流量，具备提示词日志、PII 脱敏、预算控制 | LiteLLM *（成熟）*；Kong AI Gateway *（成熟）*；ToTra *（新兴）*；ThinkWatch *（新兴）*；内部网关（第 7 章） |

**需明确记录的缺口：** L1–L3 很少能覆盖 100% 的影子使用场景（如个人设备、嵌入式 SaaS AI、离线本地模型）。仅在提供**合规替代方案**并获得高管签字确认的情况下，才可接受此类残余风险。

### AI 可接受使用政策（AI-AUP）—— 最低要求内容

| 章节 | 要求 |
|---|---|
| 已批准工具 | 明确列明工具清单（例如 ChatGPT Enterprise、Claude for Work、内部 RAG）及各自责任人 |
| 禁止处理的数据类别 | 严禁将受监管的 PII/PHI、凭证、未发布源代码、客户合同输入**消费级**工具 |
| 账户类型 | 与工作相关的 AI 必须**仅使用企业租户 / SSO**；在企业设备上劝阻或封锁个人账户 |
| 审批流程 | 为新工具提供快速审批通道（降低员工绕过管控的动机） |
| 事件报告 | 明确误粘贴或数据泄露后的上报路径 |
| 培训 | 适用情况下满足《欧盟人工智能法案》第 4 条的 AI 素养培训要求 |

应在实施大规模封锁**之前**发布 AI-AUP —— 缺乏替代方案的单纯禁令往往会加剧地下使用行为（[systemprompt.io](https://systemprompt.io/guides/shadow-ai-governance)）。

### 30 天影子 AI 落地计划（运营实施）

| 周次 | 活动 |
|---|---|
| 第 1 周 — 发现（Discover） | 从 CASB/SWG/IdP 日志盘点资产；开展开发者调研；审计浏览器扩展；梳理个人与企业 OAuth 映射关系 |
| 第 2 周 — 分类（Classify） | 对各类工具进行风险分级（公共 LLM、IDE 插件、嵌入式 SaaS AI、本地模型） |
| 第 3 周 — 赋能（Enable） | 上线合规企业级 AI 与网关；接入 SSO；针对受监管数据完成 DPA/子处理方审查 |
| 第 4 周 — 强制（Enforce） | 配置 SWG 允许/告警/阻断策略；DLP 先以**监控（monitor）**模式运行，再对最高敏感级别数据开启阻断；调优误报 |

### 技术控制措施（映射到 MLSecOps）

| 控制措施 | 影子 AI 缓解作用 | 指南参考 |
|---|---|---|
| 企业 AI 网关 | 路由所有已批准的 LLM/API 流量；记录提示词；提供熔断开关（kill switch） | 第 7 章网关、第 10 章遥测 |
| 网关处的 Presidio / DLP | 在出站提示词发出前阻断或掩码 PII | 第 4 章、第 12 章 |
| 仅限 SSO 与企业租户 | 在政策允许的情况下，于企业网络中封锁个人版 ChatGPT | 治理与 IT 身份体系 |
| 密钥扫描 | 发现代码库中的 `OPENAI_API_KEY`、Anthropic 密钥 | 第 6 章控制点 3（CP 3）、第 12 章 Gitleaks |
| 集中式 API 代理 | 开发者使用组织级代理，而非原始模型提供商密钥 | 第 5 章密钥管理 |
| 本地运行器卫生管理 | 配备镜像仓库白名单的合规本地 OpenAI 兼容运行器（如组织批准的 Docker Model Runner）；按政策要求封锁临时公共 SaaS | [附录 E.1.7](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner)、[第 5 章 OCI 制品](05-model-artifact-supply-chain.md#作为-oci-制品的模型分发层) |
| SIEM 关联分析 | 对向 AI 域名批量上传数据的行为触发告警 | 第 10 章 |

### 开源网关参考（合规路径）

以下项目为非背书性质的开源网关模式示例。**成熟度标签**沿用第 12 章标准（成熟 ≠ 新兴）。使用前请验证其许可证与运维适配度。

| 项目 | 成熟度 | 在减少影子 AI 中的作用 |
|---|---|---|
| [LiteLLM](https://github.com/BerriAI/litellm) | 成熟（Mature） | 自托管代理；虚拟密钥；团队预算；支持 100+ 模型提供商 |
| [Kong AI Gateway](https://github.com/Kong/kong) | 成熟（Mature） | 基于现有 Kong 的企业级 API 管理与 AI 插件 |
| [ToTra](https://github.com/SugaC-275/ToTra) | 新兴（Emerging） | Go 语言网关；PII 阻断；配额管理；审计日志 |
| [ThinkWatch](https://github.com/ThinkWatchProject/ThinkWatch) | 新兴（Emerging） | 企业级 AI 堡垒机；MCP + API 代理；RBAC；审计 |

提供**合规且高效的替代方案**比单纯封锁更能有效减少影子 AI 需求（[CTAIO AI 安全技术栈](https://ctaio.dev/en/ai-security/ai-security-stack/)）。

### 影子 AI 计划的 Evidence Pack 字段

| 字段 | 示例 |
|---|---|
| `shadow_ai.inventory_date` | 2026-06-01 |
| `shadow_ai.tools_discovered` | 12 unsanctioned destinations |
| `shadow_ai.sanctioned_gateway` | LiteLLM prod URL |
| `shadow_ai.dlp_mode` | monitor → enforce schedule |
| `shadow_ai.ai_aup_version` | v1.2 |
| `shadow_ai.residual_risk_accepted` | personal mobile — documented exception |

### 反模式

| 反模式 | 后果 | 替代方案 |
|---|---|---|
| 在没有企业级 AI 的情况下一刀切封锁 | 地下使用行为不降反增 | 提供合规的 ChatGPT Enterprise / 内部 RAG + 网关 |
| 第一天即仅采用 DLP 阻断模式 | 员工通过手机热点、个人笔记本绕过管控 | 监控 → 调优 → 仅对高敏感数据强制阻断 |
| 忽视嵌入式 SaaS AI | “已获批”的 Notion/Slack 内含未受治理的 AI 功能 | SSPM + 功能级策略控制 |
| 未区分个人与企业账户 | 通过 OAuth 登录个人版 Google/OpenAI | CASB 租户强制限制 |
| 将影子 AI 排除在威胁模型之外 | 由于未获批工具绕过管控，生命周期控制产生虚假安全感 | 在[第 2 章攻击面矩阵](02-scope-risk-threat-model.md#攻击面矩阵)中纳入影子 AI 行；在第 11 章实施治理 |

### 参考资料 / 来源映射

**框架与标准**
- EU AI Act：第 4 条 AI 素养（适用情况下）
- OWASP LLM Top 10：`LLM02`、`LLM03`（影子数据路径）
- MITRE ATLAS：`AML.T0057` LLM 数据泄露（LLM Data Leakage）
- `AML.T0110` AI 智能体工具投毒（未受治理的 MCP / IDE 插件）

**实施指南（本指南）**
- [AI 系统清单](02-scope-risk-threat-model.md#ai-系统资产清单)（第 2 章）
- [MCP 安全](07-llm-rag-security.md#模型上下文协议mcp安全)（第 7 章）

**运营与范围说明**
- *30 天落地计划与网关厂商列表属于运营实践模式，而非强制标准*

## OpenSSF MLSecOps 映射（2025 年白皮书）

> **归属声明：** 本指南**并非**由 OpenSSF 发布或背书。下表将 [OpenSSF 安全 MLOps 白皮书](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf) 中的生命周期阶段与安全措施映射至**本**社区参考指南的对应章节。请将 OpenSSF 文档作为其架构的权威来源；将本指南用于生命周期决策与证据模式参考。

| # | OpenSSF 生命周期阶段 | OpenSSF 安全措施（摘要） | 本指南 —— 章节 / 制品 |
|---|---|---|---|
| 1 | 规划与设计（Planning and design） | 威胁建模、安全设计、SBOM 可见性 | 第 2 章、第 6 章（前置条件）；第 5 章（`AI-BOM`） |
| 2 | 数据工程（Data engineering） | 验证、版本控制、血缘追踪、异常检测、加密 | 第 4 章；控制点 4（CP 4） |
| 3 | 实验阶段（Experimentation） | 供应链安全、投毒数据检测、实验跟踪 | 第 4 章、第 6 章（控制点 2–5） |
| 4 | ML 流水线开发与测试（ML pipeline dev & test） | 可复现性、安全制品验证、流水线测试 | 第 6 章（控制点 3、7） |
| 5 | 持续集成（Continuous integration） | SAST/SCA、策略强制执行、依赖扫描 | 第 6 章（控制点 3）；第 12 章 |
| 6 | 持续部署（Continuous deployment） | 安全部署自动化、制品检查、可信软件包 | 第 6 章（控制点 8–10）；签名 |
| 7 | 持续训练（Continuous training） | 漂移检测、重新验证、经身份验证的反馈数据 | 第 6 章（CT 周期） |
| 8 | 模型服务（Model serving） | 输入验证、访问控制、输出过滤 | 第 7 章、第 8 章；运行时网关 |
| 9 | 持续监控（Continuous monitoring） | 漂移、异常、告警、对抗性监控 | 第 10 章；SOC |
| — | 横切能力（OpenSSF 工具） | Sigstore、SLSA、Scorecard、GUAC | 第 5 章、第 12 章 |
| — | 横切能力（DevOps） | 密钥、IaC 扫描、CI 证明（attestation） | 第 6 章控制点 3；第 12 章 |
| — | 证据（Evidence） | 记录哪些安全措施已落地的审计追踪 | `Evidence Pack`（本指南） |

组织的 `Evidence Pack` 应针对每次部署记录哪些与 OpenSSF 对齐的措施——以及来自 OWASP 和 ATLAS 的 LLM/RAG/智能体控制措施——已得到实施，并与威胁模型保持一致。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）：上表所列的生命周期阶段与安全措施
- NIST AI RMF：贯穿生命周期的 Map / Govern

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [Evidence Pack](#什么是-evidence-pack)

## 可选保证分级 —— 仅供说明

> **非标准概念：** 下述分级仅为可选的组织规划辅助工具，**并非** OWASP、ISO、欧盟或行业标准。正式合规请遵循 `ISO/IEC 42001`、`ISO/IEC 23894`、`EU AI Act` 以及组织自身的法务/合规流程。

| 级别 | 示例场景 | 最低证据要求 |
|---|---|---|
| Tier 1 | 内部低影响助手 | 基础威胁模型、适用时的制品审查、运行时日志 |
| Tier 2 | 面向客户的 LLM/RAG 服务 | 生命周期决策证据、红队测试套件、经签名或防篡改的证据包 |
| Tier 3 | 高风险领域（医疗、金融、关键基础设施） | 独立安全审查、持续监控、正式风险登记册、人工监督 |

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001
- ISO/IEC 23894
- EU AI Act —— 章节注释中引用的正式合规框架
- NIST AI RMF：基于风险的保证分级（概念对齐）

**运营与范围说明**
- *Tier 1-3 表格仅为可选的组织规划辅助工具，并非 OWASP、ISO、欧盟或行业标准*

## 应用于 ML 资产的 STRIDE 与 FMEA

以下方法将成熟的威胁建模技术应用于 ML/AI 资产。它们**并非**独立发布的标准：

| 方法 | 应用场景 |
|---|---|
| `STRIDE-AI` | 将威胁映射到 ML 资产（数据、模型、API） |
| `FMEA-AI` | 借助失效模式与影响分析（FMEA）评估公平性影响与算法伤害 |
| `Color Teams` | 在 ML 开发周期中结合红队、蓝队与紫队能力 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[威胁建模决策树](https://owaspai.org/go/threatmodel/)
- ISO/IEC 23894：AI 风险评估方法（与 FMEA 相邻）

**实施指南（本指南）**
- [威胁模型模板](17-appendix-e-implementation-reference.md#e3-威胁模型模板)（附录 E.3）
- [第 2 章威胁建模](02-scope-risk-threat-model.md)（第 2 章）

**运营与范围说明**
- *`STRIDE-AI` 与 `FMEA-AI` 标签是将成熟技术应用于 ML 资产，而非独立发布的标准*

## 参考框架

| 框架 | 应用 |
|---|---|
| **`ISO/IEC 27090:2026`** | 针对 AI 特定威胁、受损情形与缓解交互的主要国际网络安全指南（`Clauses 5–7`、`Annexes A–C`；不可单独认证 —— 用于支撑 `ISO/IEC 42001` / `27001`） |
| `ISO/IEC 42001` | AI 管理体系 |
| `ISO/IEC 23894` | AI 风险管理 |
| `NIST AI RMF` | AI 系统风险管理 |
| `NIST Cyber AI Profile` (IR 8596) | 面向 AI 网络安全结果的 CSF 2.0 社区配置文件（初步草案） |
| `MITRE ATLAS` | 针对 AI 的攻击技术建模 |
| `OWASP AI Exchange` | 开放社区 AI 安全伴随指南（`ISO/IEC 27090` 的贡献方） |
| `OWASP LLM Top 10` | 大语言模型威胁（2025 版，已稳定） |
| `OWASP ML Top 10` | 机器学习模型威胁（仍处于 `draft` 草案状态） |
| `OWASP LLMSVS` / `AISVS` | 面向 LLM/AI 测试与评估的验证标准 |
| `EU AI Act` | 基于风险等级的法律合规要求 |

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**（主要 AI 网络安全指南）以及上表所列来源
- OWASP AI Exchange：[治理控制（Governance controls）](https://owaspai.org/go/governancecontrols/)（开放伴随指南）

**实施指南（本指南）**
- [NIST 网络 AI 配置文件（CSF 映射）](#nist-网络-ai-配置文件csf-映射)
- [可追溯性规范](15-conclusion-appendix.md#可追溯性与来源映射规范)（第 15 章）

## NIST 网络 AI 配置文件（CSF 映射）

[NIST IR 8596](https://csrc.nist.gov/pubs/ir/8596/iprd)（*Cybersecurity Framework Profile for Artificial Intelligence* —— 简称“Cyber AI Profile”）是一份**初始初步草案（Initial Preliminary Draft）**社区配置文件，旨在为 AI 领域排定 CSF 2.0 结果的优先级。它补充——但**不**替代——`NIST AI RMF` 或本指南的生命周期控制点。在最终版 IR 发布前，请将其作为草案指南引用。

该配置文件将工作组织为三个重点领域：**Secure**（保护 AI 系统组件）、**Defend**（AI 赋能的网络防御）以及 **Thwart**（抵御 AI 赋能攻击的韧性）。对于 MLSecOps 项目而言，**Secure** 是主要的映射面；Defend/Thwart 主要为 SOC 能力规划提供参考（[第 10 章](10-monitoring-soc-ir.md)）。

| Cyber AI Profile 主题（Secure） | CSF 结果示例 | 本指南的使用方式 |
|---|---|---|
| AI 资产与数据清单 | `ID.AM-02`、`ID.AM-07`、`ID.AM-08` | 维护模型、智能体、API/密钥、数据集/元数据以及嵌入式 AI 集成的清单 |
| 数据作为与软件同等的供应链要素 | `GV.SC-01`、`GV.SC-03`、`GV.SC-05` | 以与代码和容器同等的严肃程度对待训练和推理数据溯源（[第 5 章](05-model-artifact-supply-chain.md)） |
| AI SBOM / 组件透明度 | `GV.SC-02`（配置文件通用考量中的 AI 软件物料清单；iprd 草案中拟定的 Secure 优先级为 **3**） | 在 Evidence Pack 中记录 `SBOM` + `AI-BOM` / `ML-BOM` —— 有助于提升透明度，但并非配置文件中 Secure 领域的最高优先级 |
| 护栏、局限性与应急预案 | `GV.OC-04`、`GV.OC-05` | 向用户和运维人员清晰传达预期用途、已知失效模式及回退流程（[第 7 章](07-llm-rag-security.md#护栏的局限性)） |
| 更频繁的 AI 政策审查 | `GV.PO-02` | 以比通用 IT 政策更短的周期审查 AI AUP 与发布政策（[影子 AI 治理](#影子-ai-治理)） |
| 对抗性 / AI 特有漏洞 | `ID.RA-01`、`ID.RA-03`、`ID.RA-04` | 将对抗性输入、投毒与信息泄露纳入风险登记册及 CP7 验证 |
| 唯一 AI 身份与最小权限 | `PR.AA-01`、`PR.AA-05` | 为智能体与推理服务配置可追溯的非人类身份（[第 8 章](08-agentic-ai-security.md#ai-系统身份与最小权限csf)） |
| 超参数 / 配置变更控制 | `PR.PS-01` | 将训练和运行时配置与模型制品一并进行版本控制 |
| 隔离的 AI 流量与运行时监控 | `ID.AM-03`、`DE.CM-01`、`DE.CM-09` | 区分人类、传统自动化与 AI 发起的流量；监控镜像仓库与数据集来源（[第 10 章](10-monitoring-soc-ir.md#ai-流量分类与注册表监控)） |
| 模型/数据的事件元数据 | `RS.AN-07` | 在事件响应（IR）证据中保留数据集版本、训练时间及超参数 |

用于审计的紧凑型 **控制点 ↔ CSF 功能** 对照卡见[附录 —— 网络 AI 配置文件映射](15-conclusion-appendix.md#附录cyber-ai-profile-映射nist-ir-8596)。

> **草案状态：** iprd 草案的公开征求意见已于 2026 年 1 月结束。在合同或正式证明中声明对齐之前，请重新核查 [CSRC IR 8596](https://csrc.nist.gov/pubs/ir/8596/iprd)。

### 参考资料 / 来源映射

**框架与标准**
- NIST IR 8596 iprd (2025): *Cybersecurity Framework Profile for Artificial Intelligence (Cyber AI Profile)*. https://doi.org/10.6028/NIST.IR.8596.iprd
- NIST CSF 2.0：配置文件所使用的功能（Functions）/ 类别（Categories）/ 子类别（Subcategories）
- NIST AI RMF 1.0：互补的风险管理框架（Govern / Map / Measure / Manage）

**实施指南（本指南）**
- [参考框架](#参考框架)
- [第 15 章 —— 网络 AI 配置文件映射](15-conclusion-appendix.md#附录cyber-ai-profile-映射nist-ir-8596)

## 什么是 Evidence Pack？

`Evidence Pack`（证据包）是一组技术与管理证据的集合，用于证明 AI 系统、模型、RAG 索引、智能体配置或托管 AI 服务配置是如何构建、评估、控制与发布的。它是一种**审计证据模式**，而非强制性的 OWASP 文件格式。组织可以将其实现为带签名的 JSON、文档归档包、GRC 记录、制品库条目或其他防篡改证据机制。

Evidence Pack 是 `ISO/IEC 42001` 成文信息（documented information）和 `EU AI Act` 附件 IV 技术文档的**原材料**，而非其替代品。它为这些文档提供所需的安全证据支撑；但它本身并不足以满足管理体系或符合性文档要求，因为后者各自具有法定的结构规范。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern / Measure（文档与监控证据）
- ISO/IEC 42001：AI 管理体系的成文信息要求

**实施指南（本指南）**
- [附录 E.4 - Evidence Pack 模板](17-appendix-e-implementation-reference.md#e4-evidence-pack-模板)

**运营与范围说明**
- *Evidence Pack 字段名称遵循本项目的参考模式（[`schemas/`](../schemas/zh/README.md)）；请根据您的 GRC 工作流进行调整或扩展。*

## 机器可读的 Evidence Pack

人类可读的 PDF/JSON 导出文件对审计人员很有帮助，但每天晋级发布模型的 Level 2+ 流水线需要一个**可自动校验**的证据包，以便 SIEM/SOAR 与准入策略直接消费。

| 制品 | 位置 |
|---|---|
| JSON Schema（对齐 CycloneDX 1.6/1.7 主题 + `MLS-*` 一致性配置文件） | [`schemas/evidence-pack.schema`](../schemas/zh/evidence-pack.schema.md) |
| `in-toto` Statement v1 与 DSSE 信封（`Witness` / `Archivista`） | [`schemas/mlsecops-attestation.v1.schema.json`](../schemas/mlsecops-attestation.v1.schema.json) · [`schemas/dsse-envelope.v1.schema.json`](../schemas/dsse-envelope.v1.schema.json) · [`INTOTO-WITNESS-ARCHIVISTA`](../references/zh/INTOTO-WITNESS-ARCHIVISTA.md) |
| 示例实例（`Agentic-MCP`、`Managed-API`、`Pretraining-Distributed`、`in-toto` v1、`DSSE`） | [`schemas/evidence-pack.example`](../schemas/zh/evidence-pack.example.md) |
| 标准交叉映射与 `MLS-*` 一致性配置文件（`AISVS C1–C12`、`MAESTRO`、`ISO 42001`） | [`references/STANDARDS-ALIGNMENT.md`](../references/zh/STANDARDS-ALIGNMENT.md) |
| 受控扫描器与策略基准测试结果 | [`references/EVALUATION-BENCHMARK.md`](../references/zh/EVALUATION-BENCHMARK.md) |
| 准入 / 发布策略示例（`package main`） | [`policies/cp8_cp9_admission`](../policies/zh/cp8_cp9_admission.md) |
| Kubernetes 工作负载准入策略（`package mlsecops.k8s`） | [`policies/k8s/`](../policies/zh/k8s-README.md) |
| 配套静态 MCP/模型扫描器与 QA 验证器 | [`scripts/README.md`](../scripts/README.zh.md) |

**生产环境最低机器字段要求：** `lifecycleControlGates`（CP 4/7/8 状态 + `boundToCp9Digest`）以及 `cryptographicProvenance.cp9_checkpointVerified`。当您的工具链支持时，优先生成或附加完整的 **CycloneDX 1.6/1.7** / **SPDX 3.x AI-Data** BOM；本 Schema 是指南提供的轻量级桥梁，而非这些标准的替代品。

**长期完整性：** 随着 NIST IR 8547 过渡指南纳入您的密码学路线图，请规划将签名迁移至**后量子（post-quantum）**算法（并显式记录 `signatureMethod`）——参见[第 14 章](14-maturity-roadmap.md#后量子密码与长生命周期模型签名)。

## 推荐的 Evidence Pack 内容

| 部分 | 证据内容 |
|---|---|
| 数据（Data） | 数据来源、版本、所有者、敏感级别、扫描结果；满足供应链审查要求的溯源信息（Cyber AI Profile `GV.SC` / `ID.AM-07`） |
| 模型（Model） | 版本、参数 / 超参数、指标、哈希值、签名、训练时间戳 |
| 安全（Security） | 对抗性测试、后门测试及提示词注入测试结果 |
| 供应链（Supply chain） | `SBOM`、`AI-BOM`、漏洞情况、溯源信息（provenance） |
| 策略（Policy） | 门禁决策、策略、审批记录 |
| 部署（Deployment） | 环境版本、配置、发布方式、回滚计划 |
| 运行时（Runtime） | 遥测数据、告警、护栏决策 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern / Measure（文档证据）
- EU AI Act：第 11 条技术文档；第 12 条记录保存（高风险系统关联）
- ISO/IEC 42001：成文信息要求

**实施指南（本指南）**
- [Evidence Pack 组件](#evidence-pack-组件)
- [附录 E.4 - Evidence Pack 模板](17-appendix-e-implementation-reference.md#e4-evidence-pack-模板)

## Evidence Pack 组件

| 组件 | 内容 | 用途 |
|---|---|---|
| 模型身份（Model identity） | 哈希值、版本、来源以及构建日期 | 在安全事件与回滚中进行追踪 |
| 供应链（Supply chain） | `SBOM/AI-BOM`、`SLSA`、`in-toto` 以及溯源信息（provenance） | 供应链审计 |
| 完整性（Integrity） | 在制品受控的情况下使用 `Cosign/Sigstore` 进行数字签名及验证结果；在模型权重由提供商托管的情况下保存托管服务配置快照 | 防止制品替换或未经审查的配置漂移 |
| 安全测试（Security testing） | 来自 `ModelScan`、`ART`、提示词注入及投毒测试的报告 | 证明尽职调查（due diligence） |
| 策略（policy） | 质量决策日志、`OPA/Conftest`、豁免记录以及审批人 | 提升 `Go/No-Go` 决策的透明度 |
| 运行时（runtime） | 遥测数据、告警以及事件发生时的提示词追踪 | 事件响应与事后复盘（postmortem） |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）：SBOM、签名、溯源（Sigstore、SLSA 主题）
- OWASP LLM Top 10（2025）：`LLM03` 供应链
- OWASP ML Top 10（草案）：`ML06`

**实施指南（本指南）**
- [SBOM 与 AI-BOM](05-model-artifact-supply-chain.md#sbom-与-ai-bom)（第 5 章）
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）

## 与合规性的关系

| 框架 | 与 Evidence Pack 的关系 |
|---|---|
| `NIST AI RMF / ISO 42001` | Evidence Pack 是治理（govern）和映射（map）部分的运营级产出，用于证明控制措施已实际落地。 |
| `EU AI Act` | 对于高风险系统，关于数据、上市后监控及事件记录的文档均由证据和 SOC 遥测数据提供支撑。 |
| `ISO/IEC 23894` | 风险登记册中的各项风险必须能够追溯至威胁映射、生产检查清单及可审计的控制措施。 |

### 《欧盟人工智能法案》要求（高风险系统）到控制措施的实用映射

| EU AI Act 要求 | 本指南提供的技术输入（不构成符合性声明） |
|---|---|
| `Risk Management System`（第 9 条） | 安全风险输入：带版本控制的威胁模型（第 2 章）。**不**涵盖第 9 条中的健康/安全/基本权利范畴。 |
| `Data Governance`（第 10 条） | 数据控制、血缘追踪、PII 脱敏掩码（第 4 章）。**不**涵盖偏见/代表性评估。 |
| `Technical Documentation`（第 11 条） | 将 `Evidence Pack` 与 `AI-BOM`（第 5、11 章）作为原材料 —— 并非按附件 IV 模式组织的结构化文档。 |
| `Record-Keeping / Logging`（第 12 条） | 遥测数据、提示词/工具调用日志（第 10 章） |
| `Transparency`（第 13 条） | 模型文档、溯源信息、面向用户的说明（第 5 章） |
| `Human Oversight`（第 14 条） | `HITL` 与 `Intent Gate`（第 8 章）。**不**涵盖自动化偏见或双人核验规则。 |
| `Accuracy, Robustness, Cybersecurity`（第 15 条） | 网络安全支柱：对抗性测试、签名、运行时护栏（第 5、6、7 章）。准确率与鲁棒性声明仅作轻量覆盖。 |
| `Post-Market Monitoring`（第 72 条） | 将运行时监控与 SOC（第 10 章）作为输入 —— 而非成文的上市后监控（PMM）计划。 |

> **通用透明度义务（第 50 条 —— 适用于所有风险等级，不仅限于高风险系统）：** 对 AI 生成的音频、图像、视频或文本进行机器可读标记，以及披露 AI 交互行为，必须作为基础的提供商/部署方控制措施予以实施，而不能仅视为可选的防盗取措施。

该映射说明了 MLSecOps 技术控制措施**如何为**与 `EU AI Act` 相关的文档编制与审计活动**提供证据输入**——前提是证据能够自动维护、由法务/合规团队审查，并根据具体的部署上下文进行适配。它**不是**符合性映射。

> **超出本指南范围的内容。** 上表仅涵盖技术安全控制能够贡献证据的义务条款。它**不**涉及——也不得被解读为涵盖——被禁止的 AI 实践（第 5 条）、高风险分类（第 6 条 / 附件 III）、质量管理体系（第 17 条）、基本权利影响评估（第 27 条）、符合性评估 / 符合性声明 / CE 标志（第 43/47/48 条）、欧盟数据库注册（第 49 条）、通用目的 AI（GPAI）与系统性风险义务（第 51–55 条），或严重事件报告（第 73 条）。这些事项需要通过组织自身的合规项目与法务审查来落实。

### 参考资料 / 来源映射

**框架与标准**
- EU AI Act：上表引用的各条款
- NIST AI RMF
- ISO/IEC 42001
- ISO/IEC 23894

**实施指南（本指南）**
- [Evidence Pack 组件](#evidence-pack-组件)

### 将《欧盟人工智能法案》要求映射到 Evidence Pack 组件

下表列出了针对高风险系统的每项法律要求，应由 `Evidence Pack`（第 11 章）的哪一部分以及哪些具体证据予以覆盖：

| EU AI Act 要求 | Evidence Pack 组件 | 预期证据 |
|---|---|---|
| `Risk Management System`（第 9 条） | 策略 + 威胁模型 | 带版本控制的威胁模型文档、风险登记册、门禁决策 |
| `Data Governance`（第 10 条） | 数据 | 血缘追踪、数据契约、PII 扫描报告、数据集版本 |
| `Technical Documentation`（第 11 条） | 完整证据包 | 每次部署对应的已签名 Evidence Pack |
| `Record-Keeping / Logging`（第 12 条） | 运行时 + 策略 | 提示词/工具/检索日志、保留策略、门禁审计日志 |
| `Transparency`（第 13 条） | 模型身份 + 供应链 | 溯源信息、`AI-BOM`、模型文档、部署说明；针对生成式输出按第 50 条要求进行合成内容标记 |
| `Human Oversight`（第 14 条） | 策略 + 运行时 | `HITL` 日志、人工审批操作手册、熔断开关（kill switch） |
| `Accuracy, Robustness, Cybersecurity`（第 15 条） | 安全测试 + 完整性 | `ART`/红队报告、相对于基线的 `ASR`、签名与验证记录 |
| `Post-Market Monitoring`（第 72 条） | 运行时 | 遥测数据、SOC 告警、漂移报告、事后复盘（postmortem） |

> 本映射仅为技术指导，不构成法律意见。对 `EU AI Act` 要求的最终解释权归属组织的法务与合规团队。

## 策略即代码（Policy-as-Code）

安全策略不应仅停留在纸面文档中。在条件允许的情况下，应以可执行的形式应用于发布工作流和运行时环境中。`OPA`、`Conftest` 或内部策略引擎等工具可以承担此项工作，但核心控制目标是实现策略强制执行与可审计的决策过程——而非绑定于某一个特定工具。

策略示例（请将每条策略映射到正确的控制点）：

- 未签名 / 未验证的制品（或缺失托管 API 配置快照）：**在 CP 9 阻断**（存储/部署阶段）。CP 8 负责记录策略审批；托管 API 使用配置快照证据替代权重签名。
- 包含未脱敏 `PII` 的数据不得用于训练（**CP 4**）。
- 依赖项中存在严重漏洞将导致构建中止（**CP 3 → 4**）。
- 缺乏所需提示词注入 / 安全验证证据的 `LLM` 不得部署（**CP 7**，在 Level 2+ 级别执行阻断）。
- 缺乏 `Intent Gate` 的智能体不得调用敏感工具（**运行时 / CP 8 策略**）。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001：运行控制与策略强制执行
- OWASP AI Exchange：[治理控制（Governance controls）](https://owaspai.org/go/governancecontrols/)
- OpenSSF MLSecOps 白皮书（2025）：CI/CD 策略强制执行主题

**实施指南（本指南）**
- [生命周期控制点 4、7、8、9](06-pipeline.md#生命周期控制点)（第 6 章）
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
- [第 12 章策略示例](12-threat-control-tools-map.md#l4-策略即代码policy-as-codeopa-conftest)

## 职责分工

| 角色 | 职责 |
|---|---|
| 模型所有者（Model owner） | 定义业务目标、验收标准及业务风险 |
| ML 团队 | 训练、评估及版本记录 |
| 安全团队 | 威胁模型、安全测试及安全策略 |
| 平台团队 | 基础设施、访问控制、监控及部署 |
| 治理团队 | 合规、审计及证据管理 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern（角色与问责制）
- ISO/IEC 42001：角色、职责与权限（管理体系）
- OWASP AI Exchange：[如何组织 AI 安全（GUARD）](https://owaspai.org/go/organize/)

**实施指南（本指南）**
- [角色画像与责任共担](#角色画像与责任共担)
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）

## 角色画像与责任共担

| 角色画像 | 安全关注重点 | 责任领域 |
|---|---|---|
| `Solution / ML Architect` | 安全架构与服务边界 | 导论、生命周期控制及 MLOps 对齐 |
| `MLOps / AI Engineer` | 发布工作流、部署及持续训练（CT） | 生命周期控制与工具链 |
| `Data Scientist / Engineer` | 数据质量与实验阶段 | 数据与实验阶段 |
| `Data Governance` | `PII`、合规性及数据血缘 | 数据与合规性 |
| `Product Security` | 威胁模型、发布决策及安全保证 | 威胁与生命周期控制 |
| `SOC / IR` | 运行时、告警及事件证据 | SOC 与 Evidence Pack |

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[如何组织 AI 安全（GUARD）](https://owaspai.org/go/organize/)
- 云服务提供商责任共担模型（托管 AI 服务）

**实施指南（本指南）**
- [职责分工](#职责分工)
- [阅读路径](TABLE-OF-CONTENTS.md#阅读路径)

## 防篡改存储

证据保留的最低实用步骤：

1. 将 `Evidence Pack` 存储在启用了 `Object Lock` 的 `S3` 或同等存储服务中。
2. 使用 `Cosign` 对每个证据包进行签名，并在部署前完成验证。
3. 实行读写权限分离；审计人员应仅拥有只读权限。
4. 在发生 `P1` 级安全事件时，立即将快照保存至另一个启用了锁定的独立存储桶中。

对于有严格审计要求的组织，进阶方案是使用 `Rekor Transparency Log`（透明日志）或在清单文件（manifest）中引入哈希链。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF：Sigstore / Rekor 透明日志实践
- EU AI Act：第 12 条记录保存完整性（高风险系统关联）
- ISO/IEC 42001：成文信息控制

**实施指南（本指南）**
- [模型签名](05-model-artifact-supply-chain.md)（第 5 章）
- [Evidence Pack](#什么是-evidence-pack)

## 安全验证与保证

没有有效性度量的控制措施只是一纸空文（checkbox）。保证闭环（assurance loop）必须证明门禁确实有效，且部署决策是基于量化数值标准作出的。

```mermaid
flowchart LR
    TM[Threat Model] --> CD[Control Design]
    CD --> TH[Test Harness]
    TH --> AC[Acceptance Criteria]
    AC --> Deploy[Deploy]
    Deploy --> Monitor[Runtime Monitor]
    Monitor --> Measure[Measure]
    Measure --> Retest[Regression Retest]
```

![](../assets/diagrams/11-governance-evidence_02.png)

*图 - 连接测试框架（Test Harness）、安全验证、部署决策、生产遥测与 CT 回归测试的保证闭环。*

| 阶段 | 产出 | 责任方 |
|---|---|---|
| `Test Harness` | 在 Git 中进行版本控制的安全测试套件 | 安全团队 + MLOps |
| 安全验证（Security validation） | 指标报告与测试套件哈希值 | MLOps |
| 部署决策（Deploy decision） | 相对于基线的通过/失败（pass/fail）结论 | 模型所有者 |
| 生产环境（Production） | 与 FP/FN 相关的遥测数据及反馈 | SOC |
| CT / 重新训练（retrain） | 全套回归测试 | MLOps |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure / Manage（验证与监控）
- OWASP AI Exchange：[持续验证（Continuous validation）](https://owaspai.org/go/continuousvalidation/)
- OWASP LLMSVS

**实施指南（本指南）**
- [红队计划与安全测试节奏](06-pipeline.md#红队计划与安全测试节奏)（第 6 章）
- [验证（Verification）与确认（Validation）](#验证verification与确认validation)

## 保证指标

> 仅作阈值示例 —— 各组织必须在自身的威胁模型与安全策略中设定具体的验收标准。

| 控制措施 | 指标 | 验收示例 | 频率 |
|---|---|---|---|
| `Policy-as-Code` | 红队测试中的违规检出率 | 关键规则 100% 检出 | 每次发布 |
| `LLM Gateway` | 注入测试集的漏报率（False negative） | 关键提示词漏报率最高 5% | 每月及调优后 |
| `LLM Gateway` | 良性测试集的误报率（False positive） | 最高 2% | 每月 |
| `ART` | `ASR @ epsilon` | 最高不超过基线 + 2% | 每个新模型 |
| `RAG Ingest` | 投毒文档召回率 | 回归测试集内为 0% | 每次索引变更 |
| `Agent Output Gate` | 输出注入用例的绕过率 | 严重级绕过数为 0 | 每次智能体发布 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLMSVS：结构化测试与评估阈值
- NIST AI RMF：Measure（控制有效性）

**实施指南（本指南）**
- [安全验证与保证](#安全验证与保证)
- [治理基准测试套件](#治理基准测试套件)

**运营与范围说明**
- *示例验收阈值仅供说明；各组织必须在自身的威胁模型与策略中制定具体标准*

## 可选回归评分模式 —— 仅供说明

> **非标准概念：** 下述公式仅为**可选的内部规划辅助工具**，并非公开发布的指标，也不是 OWASP 标准。请勿将其用作合规评分、对外成熟度声明或跨组织基准对比。权重（`w1`–`w3`）必须按组织自行定义；未经归一化处理的指标不可直接进行比较。

为辅助决策，可定义一个概念性评分：

```text
score = w1 * clean_metric + w2 * (1 - ASR_or_bypass_rate) + w3 * gate_pass_rate
```

一种可能的内部决策规则是：

```text
score(new) >= score(baseline_signed) - delta
```

`delta` 的取值应在组织的威胁模型中确定。此示例不应替代关键控制措施的显式发布准入标准。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure（量化风险评估 —— 概念对齐）
- ISO/IEC 23894：风险处置与接受准则

**运营与范围说明**
- *回归评分公式与权重仅为可选的内部规划辅助工具，并非公开发布的指标或 OWASP 标准*

## 治理基准测试套件

为使保证工作具备可重复性，安全基准测试套件必须实现版本化与可追溯：

1. 在代码库中使用诸如 `security-suite-v1.x` 的标签维护测试套件。
2. 对门禁或护栏的任何变更都应触发在 CI 中重新运行该套件。
3. 将测试结果连同套件哈希值、执行日期及模型版本一并记录在 `Evidence Pack` 中。
4. 漏报（false negative）—— 即本应被阻断却成功穿透的攻击 —— 应作为事件或缺陷进行跟踪，且其严重等级应高于误报（false positive）。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[持续验证（Continuous validation）](https://owaspai.org/go/continuousvalidation/)
- [AI 安全测试概览](https://owaspai.org/go/testing/)
- OpenSSF MLSecOps 白皮书（2025）：可复现安全测试主题

**实施指南（本指南）**
- [红队计划与安全测试节奏](06-pipeline.md#红队计划与安全测试节奏)（第 6 章）
- [Evidence Pack](#什么是-evidence-pack)

## 验证（Verification）与确认（Validation）

| 维度 | `Verification`（验证） | `Validation`（确认） |
|---|---|---|
| 核心问题 | 控制措施是否正确实施？ | 模型或系统是否足以投入生产？ |
| 示例 | OPA 规则已部署且网关处于流量路径中 | `ASR`、绕过率与准确率处于可接受范围 |
| 所在位置 | 基础设施审计与生产检查清单 | 安全验证与金丝雀发布（Canary） |

成熟度 Level 2 意味着具备稳定的门禁与测试套件。成熟度 Level 3 意味着已在 SOC 中落地自动化回归评分与漏报（false negative）错误追踪机制。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001：验证与确认主题（管理体系）
- NIST AI RMF：Measure（测试充分性与运营充分性对比）

**实施指南（本指南）**
- [成熟度路线图](14-maturity-roadmap.md)（第 14 章）
- [保证指标](#保证指标)

## 漏洞披露与外部情报源

`MLSecOps` 治理不应局限于组织内部。组织必须建立接收和发布模型/AI 基础设施漏洞的通道：

| 来源 / 机制 | 应用 |
|---|---|
| `huntr` (huntr.com) | 专注 AI/ML 的漏洞赏金平台，用于接收漏洞报告 |
| `AI Vulnerability Database (AVID)` | 已知模型漏洞数据库 |
| `AI Incident Database` | 来自真实 AI 安全事件的经验教训 |
| `MITRE ATLAS` | 攻击者战术与技术的更新 |
| AI 安全研究文献 | 越狱 / 提示词注入技术往往率先出现在学术或 arXiv 论文中（Cyber AI Profile `ID.RA-02` 考量因素）—— 应将其与传统情报源一同纳入 CTI |
| 内部 `Coordinated Vulnerability Disclosure`（协调漏洞披露） | 用于报告本组织模型漏洞的正式渠道 |

建议：为组织的 AI 模型与 API 定义 `security.txt` 或 CVD 流程，并定期将这些情报源的结果反馈至威胁模型（第 2 章）与测试套件（第 6 章）。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：战术/技术更新 - https://atlas.mitre.org/
- NIST IR 8596 iprd：Cyber AI Profile —— 面向 AI 攻击的学术/研究 CTI（`ID.RA-02`）
- OpenSSF：协调漏洞披露实践
- OWASP AI Exchange：[AI 计划 / 清单](https://owaspai.org/go/aiprogram/)

**实施指南（本指南）**
- [威胁模型](02-scope-risk-threat-model.md)（第 2 章）
- [红队计划](06-pipeline.md#红队计划与安全测试节奏)（第 6 章）

## 实践原则

从组织视角来看，如果一个模型不可审计，它就不可信。证据必须在构建与发布模型的过程中同步生成——而不是在安全事件发生之后才补救，更不能依靠手工拼凑。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001
- EU AI Act 高风险文档主题（参见[与合规性的关系](#与合规性的关系)）

**实施指南（本指南）**
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
