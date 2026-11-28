# 第 3 章：自主 AI 威胁与攻击性 AI 行动

> **范围说明：** 标记为 *新兴（emerging）* 的章节描述处于研究阶段或未来可能出现的能力。标记为 *已证实 / 活跃模式（demonstrated / active patterns）* 的章节反映在 MITRE ATLAS 中被归类为 *Demonstrated*（ATLAS 自身的成熟度评级）或已有公开事件的技术；该标签表示已编目技术的成熟度，并不代表在所有情况下都存在特定的实际野外（in-the-wild）攻击活动。在威胁建模和控制措施投入中，**应优先处理已证实的风险**。

> **伦理与负责任使用：** 本章描述对手能力，旨在帮助防御者进行威胁建模和控制措施测试。它**并非**用于构建攻击性工具的指南。红队演练与研究活动需要获得**书面授权**、经过法律审查、遵守数据处理规则，并对影响第三方的任何发现进行协调披露。切勿将这些模式用于您不拥有或未获得明确测试许可的系统。

## 阅读优先级

| 优先级 | 章节 | 原因 |
|---|---|---|
| **1 — 优先实施** | 智能体工具滥用、记忆投毒、侦察、横向移动、算力劫持、数据外泄、运行时行为威胁 | 具有明确控制映射的活跃模式 |
| **2 — 设计阶段考虑** | AI 蠕虫（Morris II）、新兴恶意软件/漏洞利用主题 | 影响架构设计；优先级不应高于已证实的风险 |
| **3 — 持续监控** | 新兴威胁汇总表 | 跟踪研究进展；每季度调整一次模型 |

智能体（Agent）与 MCP 模式的控制措施见 [第 8 章](08-agentic-ai-security.md)。应将智能体同时视为**攻击受害者**和潜在的**内部威胁**（[智能体作为内部威胁](08-agentic-ai-security.md#智能体作为内部威胁而不仅是受害者)）。运行时与 SOC 相关内容见 [第 10 章](10-monitoring-soc-ir.md)。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Map（风险优先级排序）
- 针对已证实与新兴威胁类别的 MITRE ATLAS 案例研究

**实施指南（本指南）**
- 本章中的阅读优先级与已证实/新兴标签
- [第 2 章攻击面](02-scope-risk-threat-model.md#攻击面矩阵)

## 概述

传统网络攻击通常依赖于预定义工具、脚本和人工指挥的执行流程。现代 AI 赋能的攻击越来越多地利用大语言模型（LLM）、自主智能体、外部工具、持久化记忆以及动态推理。

自主 AI 威胁能够在极少人工干预的情况下观察环境、推理目标、选择行动、调整策略并执行操作——将 MLSecOps 威胁格局从固定的恶意软件执行路径进一步扩展。

```text
Traditional:  Payload → Execution → Fixed Behavior
Autonomous:   Observation → Reasoning → Decision → Action → Adaptation
```

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：自主与智能体技术（例如 `AML.T0053`、`AML.T0080`、`AML.T0084`）
- OWASP LLM Top 10 (2025)：`LLM06` 过度代理（Excessive Agency）
- OWASP AI Exchange：[Agentic AI threats](https://owaspai.org/go/agenticaithreats/)

**实施指南（本指南）**
- [MLSecOps 生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）

---

## 智能体工具滥用 *(已证实 / 活跃模式)*

自主智能体可与文件系统、数据库、API、浏览器以及云服务进行交互。

| 威胁 | 示例 |
|---|---|
| 工具滥用（Tool Abuse） | 执行危险命令 |
| 工具注入（Tool Injection） | 篡改工具参数 |
| 未授权操作（Unauthorized Actions） | 权限过大 |
| API 滥用（API Abuse） | 数据外泄 |

> **控制措施：** 工具误用/滥用对应 `ASI02`——见 [第 8 章](08-agentic-ai-security.md#智能体攻击面)（六域模型、`Intent Gate`、推荐/禁止事项 DO/DON'Ts）。基于 MCP 托管的工具会引入 `MCP01`–`MCP10` 风险——见 [第 7 章 — MCP 安全](07-llm-rag-security.md#模型上下文协议mcp安全) 与 [第 2 章攻击面](02-scope-risk-threat-model.md#攻击面矩阵)。

### 参考资料 / 来源映射

**框架与标准**
- OWASP Agentic / `ASI02` 工具误用（Tool Misuse）
- MITRE ATLAS：`AML.T0053` AI 智能体工具调用（AI Agent Tool Invocation）
- `AML.T0086` 通过 AI 智能体工具调用实现外泄（Exfiltration via AI Agent Tool Invocation）
- OWASP MCP Top 10 (2025)：工具投毒与意图颠覆主题（`MCP03`、`MCP06`）

**实施指南（本指南）**
- [第 8 章 - 工具信任边界](08-agentic-ai-security.md#工具信任边界)

---

## 记忆投毒 *(已证实 / 活跃模式)*

长期记忆与 RAG 上下文会引入持久化操纵风险：导致未来的错误推理、权限提升以及上下文污染。详细控制措施见 [第 8 章 — 记忆投毒](08-agentic-ai-security.md#记忆投毒)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0080` AI 智能体上下文投毒（AI Agent Context Poisoning）
- `AML.T0070` RAG 投毒（RAG Poisoning）
- OWASP LLM Top 10 (2025)：`LLM08` 向量与嵌入弱点（Vector and Embedding Weaknesses，与记忆/RAG 相邻）

**实施指南（本指南）**
- [第 8 章 - 记忆投毒](08-agentic-ai-security.md#记忆投毒)

---

## AI 驱动的侦察 *(已证实 / 活跃模式)*

AI 提升了针对 AI 专属资产的侦察效率：

- 推理端点、模型仓库（Model Registries）、GPU 集群
- 向量数据库、智能体框架、RAG 基础设施
- 将智能体、数据存储与权限关联起来的攻击面图谱

**MLSecOps 响应：** 资产清单管理、攻击面管理、限制暴露的元数据、监控异常的探测流量。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0084` 发现 AI 智能体配置（Discover AI Agent Configuration）

**实施指南（本指南）**
- [AI 系统清单](02-scope-risk-threat-model.md#ai-系统资产清单)（第 2 章）

---

## AI 驱动的横向移动 *(已证实 / 活跃模式)*

超出传统主机到主机移动的传播路径：

- 模型仓库、向量数据库、智能体通信通道、MLOps 工作流、CI/CD
- 示例链条：被攻陷的智能体 → 工具访问 → 内部 API → 敏感系统

**控制措施：** 最小权限、分段隔离、`Intent Gate`、每个智能体跳数（hop）处的策略执行点（PEP）——见 [第 8 章](08-agentic-ai-security.md#多智能体)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0053` AI 智能体工具调用（链式工具/API 滥用）
- NIST AI RMF：Govern / Map（授权边界）

**实施指南（本指南）**
- [第 8 章 - 多智能体](08-agentic-ai-security.md#多智能体)

---

## AI 算力劫持 *(已证实 / 活跃模式)*

| 场景 | 影响 |
|---|---|
| GPU 窃取 / 非法推理 | 成本上升、可用性下降、治理违规 |
| 资源耗尽 | 对 AI 计算能力造成拒绝服务 |

**控制措施：** GPU 配额、节点污点（node taints）、运行时监控、利用率异常检测——见 [第 10 章](10-monitoring-soc-ir.md)、[第 16 章](16-kubernetes-deployment-reference.md#gpu-隔离与共享推理)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0034` 成本收割（Cost Harvesting）
- `AML.T0029` AI 拒绝服务（Denial of AI Service）
- OWASP LLM Top 10 (2025)：`LLM10` 无限制消耗（Unbounded Consumption）

**实施指南（本指南）**
- [第 16 章 - GPU 隔离](16-kubernetes-deployment-reference.md#gpu-隔离与共享推理)

---

## 自主数据外泄 *(已证实 / 活跃模式)*

通过生成响应、工具输出、记忆、RAG 检索以及智能体间通信实现的数据外泄。敏感数据包括凭据、个人身份信息（PII）、专有代码以及知识产权（IP）。

**控制措施：** 四阶段外泄模型——见 [第 8 章](08-agentic-ai-security.md#数据渗漏模型)；DLP 与出站控制——见 [第 7 章](07-llm-rag-security.md)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0086` 通过 AI 智能体工具调用实现外泄（Exfiltration via AI Agent Tool Invocation）
- `AML.T0057` LLM 数据泄露（LLM Data Leakage）
- OWASP LLM Top 10 (2025)：`LLM02` 敏感信息泄露（Sensitive Information Disclosure）

**实施指南（本指南）**
- [第 8 章 - 数据外泄模型](08-agentic-ai-security.md#数据渗漏模型)

---

## 运行时行为威胁 *(已证实 / 活跃模式)*

仅依赖特征签名（signature-only）的检测已远远不够。应重点监控以下行为：

- 意外的推理路径与异常的工具使用
- 权限异常与智能体协同激增
- 异常的记忆写入与上下文操纵尝试

将检测指标映射到 SOC 剧本（playbooks）与 `MITRE ATLAS`——见 [第 10 章](10-monitoring-soc-ir.md)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：运行时与监控技术（见 [第 10 章 ATLAS 映射表](10-monitoring-soc-ir.md#使用-mitre-atlas-进行威胁分析)）
- NIST AI RMF：Measure / Manage

**实施指南（本指南）**
- [第 10 章 - 检测工程](10-monitoring-soc-ir.md#检测工程)

---

## 新兴与研究阶段威胁 *(汇总)*

以下主题**并非**被永久降级——它们会影响设计决策——但不应取代针对上述已证实风险的控制措施。

| 主题 | 概述 | 防御关注点 |
|---|---|---|
| 自主 AI 恶意软件 *(新兴)* | 能够自适应调整目标和规避检测的 LLM/智能体恶意软件 | 沙箱隔离、出站控制、行为监控 |
| 自主漏洞利用生成 *(新兴)* | 从漏洞到可利用载荷的 AI 辅助武器化 | 补丁修复速度、漏洞情报、最小权限 |
| AI 蠕虫（如 Morris II）*(新兴)* | 实验室中通过被投毒的 RAG/智能体邮件传播的概念验证（PoC）蠕虫——尚未在野外广泛传播 | 摄取控制、工具限制、信任边界 |
| 自主权限提升 *(新兴 / 合理推测)* | 工具链式调用与委派滥用 | 递归深度限制、PEP、人工介入（HITL） |
| AI 辅助持久化 *(新兴)* | 自适应调度、记忆持久化、智能体自我复制 | 记忆生存时间（TTL）、会话控制、工具审计 |
| AI 辅助防御规避 *(新兴)* | 轮换提示词、工具和行为模式以绕过阈值 | 行为基线、多信号联合检测 |

**Morris II 参考文献：** Cohen, S. et al. (2024). *Here Comes the AI Worm (Morris II): Zero-click Worms Targeting GenAI-Powered Applications* —— 应将其视为设计阶段与监控层面的关注点，而非野外攻击基线。

### 参考资料 / 来源映射

**实施指南（本指南）**
- 上述 [阅读优先级](#阅读优先级) 与已证实/新兴对照表中的范围标签

**运维与范围说明**
- *Cohen, S. et al. (2024). Morris II AI 蠕虫 PoC —— 属于新兴阶段 / 尚未纳入标准化基线控制；上表中的主题属于新兴或合理推测类别 —— 请优先实施已证实章节的控制措施*

---

## MLSecOps 威胁建模考量

| 生命周期阶段 | 威胁示例 |
|---|---|
| 获取（Acquisition） | 被投毒的模型 |
| 训练（Training） | 数据投毒 |
| 微调（Fine-Tuning） | 后门植入 |
| 部署（Deployment） | 错误配置 |
| 运行时（Runtime） | 自主攻击 |
| 监控（Monitoring） | 检测绕过 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：跨生命周期的 Map / Measure
- ISO/IEC 42001：AI 系统生命周期风险（管理体系视角）

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [威胁模型模板](17-appendix-e-implementation-reference.md#e3-威胁模型模板)（附录 E.3）

---

## 与现有框架的关系

这些威胁与 OWASP LLM/ML Top 10、`MITRE ATLAS`、智能体安全框架以及 MLSecOps 生命周期模型存在交叉重叠。具体映射示例如下（为技术级示例，非全量覆盖）：

* `LLM01` 提示词注入（Prompt Injection） → `AML.T0051` LLM 提示词注入（LLM Prompt Injection）
* `LLM03` 供应链（Supply Chain） → `AML.T0058` 发布投毒模型（Publish Poisoned Models）
* `LLM04` 数据与模型投毒（Data and Model Poisoning） → `AML.T0020` 投毒训练数据（Poison Training Data）；RAG 语料投毒亦与 `AML.T0070` 相关
* `LLM06` 过度代理（Excessive Agency） → `AML.T0053` AI 智能体工具调用（AI Agent Tool Invocation）
* `LLM08` 向量与嵌入弱点（Vector and Embedding Weaknesses） → `AML.T0070` RAG 投毒（RAG Poisoning）、`AML.T0066` 检索内容构造（Retrieval Content Crafting）
* AI 侦察 → `AML.T0084` 发现 AI 智能体配置（Discover AI Agent Configuration）
* 智能体记忆/上下文攻击 → `AML.T0080` AI 智能体上下文投毒（AI Agent Context Poisoning）
* 模型窃取（Model extraction） → `AML.T0024` 通过 AI 推理 API 外泄（Exfiltration via AI Inference API）
* 通过提示词导致的 LLM 数据泄露 → `AML.T0057` LLM 数据泄露（LLM Data Leakage）
* 智能体工具外泄 → `AML.T0086` 通过 AI 智能体工具调用实现外泄（Exfiltration via AI Agent Tool Invocation）
* 资源滥用 → `AML.T0034` 成本收割（Cost Harvesting）

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 6 条款（`6.5` 模型外泄、`6.8` 敏感输出、`6.9` 提示词注入、`6.11.4` 智能体最小权限）及附录 B（传统网络攻击的 AI 变体）
- MITRE ATLAS：上文列出的 `AML.T*` 映射
- OWASP LLM Top 10 (2025)：上文列出的编号
- OWASP AI Exchange：[Threats overview](https://owaspai.org/go/threatsoverview/)（开放配套参考）

**实施指南（本指南）**
- [第 12 章 - MITRE ATLAS 映射](12-threat-control-tools-map.md#mitre-atlas-映射)

---

## 本章小结

自主 AI 将威胁从静态恶意软件扩展到了侦察、横向移动、工具滥用、记忆投毒、资源劫持和自适应规避。MLSecOps 计划必须在整个生命周期中持续评估智能体行为、工具交互、记忆完整性以及运行时自主性——首先从本章中的**已证实模式**以及第 2、7、8 和 10 章中的控制映射着手。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：上文 [与现有框架的关系](#与现有框架的关系) 中映射的技术
- OWASP LLM Top 10 (2025)
- OWASP Agentic (`ASI02`)

**实施指南（本指南）**
- [第 2 章](02-scope-risk-threat-model.md) - [第 7 章](07-llm-rag-security.md) - [第 8 章](08-agentic-ai-security.md) - [第 10 章](10-monitoring-soc-ir.md)
