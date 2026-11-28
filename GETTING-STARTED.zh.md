# 快速上手

> **语言 / Languages:** [English (Default)](GETTING-STARTED.md) · [فارسی (Persian)](GETTING-STARTED.fa.md) · **中文 (简体)**

**MLSecOps 参考模型与实践指南**快速入口。  
完整章节清单：[TABLE-OF-CONTENTS.md](chapters-zh/TABLE-OF-CONTENTS.md)。

> **深入阅读各章节前请先从这里开始。** 本仓库定义了一套**开源 MLSecOps 参考模型与控制架构**（配套机器可读 [`schemas/`](schemas/zh/README.md) 与 [`policies/`](policies/zh/README.md) 示例）——它既不是可开箱即用的商业 CI/CD 产品，也不是经认证的 ISO/EU 标准。请根据您自身的平台调整表格、Schema 与工具示例。

---

## 60 秒掌握核心术语

| 术语 | 含义 | **不是**什么 |
|------|--------|-------------------|
| **控制点（`CP`）1–10** | 生命周期中产生证据或做出决策的位置（[第 6 章](chapters-zh/06-pipeline.md)） | 某个强制性的 Jenkins/GitHub Actions 任务 |
| **发布决策** | **`CP 4, 7, 8`** — 策略性放行/不放行（go/no-go） | 签名 / 配置快照 |
| **完整性检查点** | **`CP 9`** — 当缺少签名/证明/验证（或托管配置证据）时阻断**入库/部署** | 与 4/7/8 同类型的第四道“策略发布门禁” |
| **成熟度 Level 1 / 2 / 3** | 安全体系的强健程度（[第 14 章](chapters-zh/14-maturity-roadmap.md)） | ISO/EU 认证 |
| **`Evidence Pack`** | 每次发布对应的可审计证据包（[第 11 章](chapters-zh/11-governance-evidence.md#什么是-evidence-pack)） | 从本仓库下载的某个软件产品 |
| **`Baseline`（指标）** | 用于回归检测的已签名参考模型/指标 | “最低安全基线”强制集合（完全不同的概念） |

规范决策卡片：[发布决策模型](chapters-zh/06-pipeline.md#发布决策模型)。

---

## 先看哪个框架？

| 您需要… | 先阅读 |
|-----------|------------|
| 正式的 AI 网络安全标准（威胁、安全受损、缓解措施交互关系） | **ISO/IEC 27090:2026**（指导性标准 — Clause 5–7 与 Annex A–C） |
| 开放社区威胁/控制伴随参考 | [OWASP AI Exchange](https://owaspai.org)（ISO/IEC 27090 的开放贡献方） |
| 何时阻断发布 + 需要留存哪些证据 | **本指南**（[第 6 章](chapters-zh/06-pipeline.md)、[附录 E](chapters-zh/17-appendix-e-implementation-reference.md)） |
| 组织级 AI 风险项目 / AIMS / CSF 语言 | ISO/IEC 42001 / NIST AI RMF；可选差距分析视角：NIST IR 8596（**iprd 草案 — 非认证**） |
| 工具示例（**切勿**全部安装） | [第 12 章](chapters-zh/12-threat-control-tools-map.md) — 按成熟度标签按需选用 |

关系说明详情：[第 1 章 — 与 ISO/IEC 27090:2026 的关系](chapters-zh/01-intro.md#与-isoiec-270902026-的关系) · [与 OWASP AI Exchange 的关系](chapters-zh/01-intro.md#与-owasp-ai-exchange-的关系)。

---

## 快速入门（5 分钟）

1. 阅读[为何本指南至关重要](chapters-zh/01-intro.md#为什么本指南至关重要)（第 1 章）
2. 浏览[本指南的增量价值](chapters-zh/01-intro.md#本指南在-isoiec-27090owaspopenssf-和-nist-之外增加了什么)（第 1 章）  
3. 浏览[攻击面矩阵](chapters-zh/02-scope-risk-threat-model.md#攻击面矩阵)（第 2 章）  
4. 审阅[生命周期控制点](chapters-zh/06-pipeline.md#生命周期控制点) + [发布决策模型](chapters-zh/06-pipeline.md#发布决策模型)（第 6 章）  
5. 打开[主映射表](chapters-zh/12-threat-control-tools-map.md#主要映射)（第 12 章）  

---

## 初涉 AI 安全？

推荐的首轮阅读顺序：

1. [第 1 章 — 引言](chapters-zh/01-intro.md)
2. [第 2 章 — 范围与威胁模型](chapters-zh/02-scope-risk-threat-model.md)
3. [第 3 章 — 威胁态势](chapters-zh/03-threat-landscape.md)
4. [第 6 章 — 生命周期控制模型](chapters-zh/06-pipeline.md)
5. [第 7 章 — LLM 与 RAG 安全](chapters-zh/07-llm-rag-security.md)
6. [第 12 章 — 威胁、控制与工具映射](chapters-zh/12-threat-control-tools-map.md)

随后按下方角色路径分叉深入（请避免直接跳入第 7 或第 12 章的中间部分）。

---

## 按角色的阅读路径（每条 5 个链接）

| 角色 | 路径 |
|------|------|
| **架构师** | [第 2 章攻击面](chapters-zh/02-scope-risk-threat-model.md#攻击面矩阵) → [第 6 章发布决策](chapters-zh/06-pipeline.md#发布决策模型) → [附录 E.1 卡片](chapters-zh/17-appendix-e-implementation-reference.md#e1-架构卡片) → [E.2 矩阵](chapters-zh/17-appendix-e-implementation-reference.md#e2-决策矩阵) → [第 12 章主映射](chapters-zh/12-threat-control-tools-map.md#主要映射) |
| **AppSec / AI 安全** | [第 3 章威胁](chapters-zh/03-threat-landscape.md) → [第 6 章 CP7 验收](chapters-zh/06-pipeline.md#控制点-7-测试验收条件) → [第 7 章 LLM/RAG](chapters-zh/07-llm-rag-security.md) → [第 10 章 SOC](chapters-zh/10-monitoring-soc-ir.md) → [第 12 章工具](chapters-zh/12-threat-control-tools-map.md) |
| **ML / MLOps** | [第 6 章控制点](chapters-zh/06-pipeline.md#生命周期控制点) → [第 5 章供应链](chapters-zh/05-model-artifact-supply-chain.md) → [第 4 章数据/隐私](chapters-zh/04-data-security-privacy.md) → [第 9 章反模式](chapters-zh/09-anti-patterns.md) → [E.4 Evidence Pack](chapters-zh/17-appendix-e-implementation-reference.md#e4-evidence-pack-模板) |
| **平台 / SRE** | [第 16 章 K8s](chapters-zh/16-kubernetes-deployment-reference.md) → [第 6 章](chapters-zh/06-pipeline.md) → [第 10 章](chapters-zh/10-monitoring-soc-ir.md) → [E.7.3 自托管](chapters-zh/17-appendix-e-implementation-reference.md#e73-示例-c自托管模型平台kubernetes-上的-vllmkserve) → [第 5 章签名](chapters-zh/05-model-artifact-supply-chain.md#溯源与签名) |
| **GRC / 合规** | [第 11 章 Evidence Pack](chapters-zh/11-governance-evidence.md#什么是-evidence-pack) → [第 14 章成熟度](chapters-zh/14-maturity-roadmap.md) → [第 15 章术语表](chapters-zh/15-conclusion-appendix.md#简明术语表) → [Cyber AI Profile 映射](chapters-zh/15-conclusion-appendix.md#附录cyber-ai-profile-映射nist-ir-8596) → [附录 D 托管 AI](chapters-zh/15-conclusion-appendix.md#附录-d托管-ai-服务安全参考) |

---

## 按目标检索

| 目标 | 路径 |
|------|------|
| 高管概览 | 第 [1](chapters-zh/01-intro.md) → [2](chapters-zh/02-scope-risk-threat-model.md) → [14](chapters-zh/14-maturity-roadmap.md) 章 |
| 理解威胁 | 第 [3](chapters-zh/03-threat-landscape.md) → [2](chapters-zh/02-scope-risk-threat-model.md) → [13](chapters-zh/13-case-studies.md) 章 |
| 实施生命周期控制 | 第 [6](chapters-zh/06-pipeline.md) → [12](chapters-zh/12-threat-control-tools-map.md) → [15 检查清单](chapters-zh/15-conclusion-appendix.md#生产运维检查清单) 章 |
| LLM / RAG / Agent | 第 [7](chapters-zh/07-llm-rag-security.md) → [8](chapters-zh/08-agentic-ai-security.md) → [9](chapters-zh/09-anti-patterns.md) 章 · [AARM 对齐](references/zh/AARM-ALIGNMENT.md) |
| 仅使用托管 AI API | 第 [2 章托管 AI](chapters-zh/02-scope-risk-threat-model.md#托管-ai-服务安全参考) → [7](chapters-zh/07-llm-rag-security.md) → [附录 D](chapters-zh/15-conclusion-appendix.md#附录-d托管-ai-服务安全参考) |
| Shadow AI / 治理 | 第 [2](chapters-zh/02-scope-risk-threat-model.md) → [11](chapters-zh/11-governance-evidence.md) → [13 三星案例](chapters-zh/13-case-studies.md) 章 |
| MCP 安全 | 第 [7 章 MCP](chapters-zh/07-llm-rag-security.md#模型上下文协议mcp安全) → [8](chapters-zh/08-agentic-ai-security.md) → [12](chapters-zh/12-threat-control-tools-map.md) → [13 MCP 实验案例](chapters-zh/13-case-studies.md) 章 |
| SOC / 运营 | 第 [10](chapters-zh/10-monitoring-soc-ir.md) → [11](chapters-zh/11-governance-evidence.md) 章 |
| Kubernetes | 第 [16](chapters-zh/16-kubernetes-deployment-reference.md) 章 |
| **生产落地** | **[附录 E](chapters-zh/17-appendix-e-implementation-reference.md)** → 第 [6](chapters-zh/06-pipeline.md) 章 → 第 [12](chapters-zh/12-threat-control-tools-map.md) 章 |

---

## 最低安全基线（切勿混用级别）

摘自[发布决策模型](chapters-zh/06-pipeline.md#发布决策模型)：

1. **Level 1（基础级）：** 在 **`CP 4` 与 `8`** 记录正式决策；**`CP 7`** 在每次发布时运行并**记录结果**（暂不强制阻断）；**`CP 9`** 完整性证据为**强制要求**（签名**或**托管 API 配置快照）。  
2. **Level 2+ / 生产级：** **`CP 4, 7, 8`** 在每次发布/持续训练（CT）周期均启用**阻断**（除非存在经过正式审计的例外豁免）；当缺少完整性证据时，**`CP 9`** 仍会**阻断入库/部署**——在**准入（Admission）**阶段绑定 `CP 8` 审批通过的摘要（[第 6 章](chapters-zh/06-pipeline.md#将-cp-8-绑定至-cp-9消除-toctou-间隙)）。  
3. 每次发布配套 **`Evidence Pack`**（模板 + 已填写示例：[附录 E.4](chapters-zh/17-appendix-e-implementation-reference.md#e4-evidence-pack-模板)；机器可读 Schema：[`schemas/`](schemas/zh/README.md)）。  
4. 向 SOC 发送运行时遥测数据，并对提示词/响应采取隐私感知的处理措施（第 10 章与第 4 章）。  
5. 选择与您技术栈匹配的架构卡片（[附录 E.1](chapters-zh/17-appendix-e-implementation-reference.md#e1-架构卡片)）。  

成熟度详情：[第 14 章](chapters-zh/14-maturity-roadmap.md)。

> **流水线与参考工具：** 参考 Conftest/OPA 示例位于 [`policies/`](policies/zh/README.md)（包含 [`policies/k8s/`](policies/zh/k8s-README.md) 中的 Kubernetes 工作负载规则），Evidence Pack JSON Schema 位于 [`schemas/`](schemas/zh/README.md)，快速静态 MCP/模型扫描与仓库检查位于[配套脚本](scripts/README.md)（`scripts/ai_security_scan.py`、`scripts/verify_repo.py`）。它们用于演示第 5、6、8、11、12 与 16 章的控制意图——投入生产使用前请按需适配。

---

## 格式

| 格式 | 位置 |
|--------|----------|
| Markdown（源文件） | 本仓库中的 `chapters-en/*.md` |
| 文档站点 | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| 维护者网站 | [mhsec.me](https://mhsec.me) |
| Word（可选） | 本地构建：`python scripts/build-docx.py --render-mermaid` |

---

## 反馈建议

欢迎协助改进本指南：[提交 Issue](https://github.com/MHaghighian/MLSecOps/issues) 或[发起讨论](https://github.com/MHaghighian/MLSecOps/discussions)。
