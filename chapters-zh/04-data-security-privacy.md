# 第 4 章：数据安全与隐私

## 数据安全的重要性

模型的行为很大程度上源于其训练所用的数据或运行时使用的数据。如果数据被投毒、不完整、包含敏感信息、来源不明或超出数据契约（data contract）范围，模型也可能产生不安全、有偏见或不可审计的输出。

在 `MLSecOps` 中，数据安全不仅仅是训练前的控制措施。数据必须在整个路径中受到控制：采集、清洗、标注、存储、版本控制、训练、`Fine-tuning`（微调）、`RAG` 中的检索以及监控。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：条款 `6.2`（数据投毒）、条款 `6.11.4`（AI 系统/数据溯源）、条款 5（`dev` 环境安全）
- MITRE ATLAS：`AML.T0020` 投毒训练数据（Poison Training Data）
- OWASP ML Top 10（草案）：`ML02` 数据投毒（Data Poisoning）
- OWASP AI Exchange：[数据投毒（Data poisoning）](https://owaspai.org/go/datapoison/)、[开发期数据泄露（Development-time data leak）](https://owaspai.org/go/devdataleak/)（开放配套指南）

**实施指南（本指南）**
- [生命周期控制点 4](06-pipeline.md#生命周期控制点)（第 6 章）

## 基础数据控制

| 控制项 | 目的 |
|---|---|
| `Schema Validation`（模式校验） | 确保数据结构、字段类型和取值范围正确 |
| `PII Detection & Masking`（PII 检测与脱敏） | 识别并移除或遮蔽敏感信息 |
| 数据集匿名化 | 在训练前使用 `ARX`、`Presidio` 或 `DeepPrivacy2` 等工具进行匿名化处理 |
| `Dataset Lineage`（数据集血缘） | 记录数据来源、变更及流转路径 |
| `Data Contract`（数据契约） | 在数据生产方和消费方之间定义正式协议 |
| `Data Versioning`（数据版本控制） | 支持训练复现与历史版本审查 |
| 访问控制 | 基于角色和实际需求限制数据访问 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Map（数据上下文）；Measure（数据质量）
- ISO/IEC 42001：AI 系统数据（管理体系）
- OWASP AI Exchange：[数据限制（Data limitation）](https://owaspai.org/go/datalimit/)
- [数据隔离（SEGREGATE DATA）](https://owaspai.org/go/segregatedata/)

**实施指南（本指南）**
- [投毒分类法](05-model-artifact-supply-chain.md#全生命周期投毒分类体系)（第 5 章）

## 隐私

训练数据可能包含个人信息、组织数据、内部通信、源代码、操作日志或机密文档。未经适当控制而使用这些数据可能导致直接或间接泄露。

重要的隐私风险包括：

- 在模型输出中复现训练数据
- 通过 `RAG` 泄露数据
- 检索到用户无权查看的文档
- 在日志或智能体（Agent）内存中存储敏感信息
- 在实验环境或 `Notebook` 中使用真实数据

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 隐私概览（AI privacy overview）](https://owaspai.org/go/aiprivacy/) —— 侧重法律/隐私合规体系深度要求；本指南仅涵盖可落地的 MLSecOps 数据控制措施
- NIST AI RMF：Govern / Map（隐私与危害上下文）

**实施指南（本指南）**
- [提示词与遥测日志记录 vs 隐私](#提示词与遥测日志记录-vs-隐私gdpr-ccpa)

## 用于扫描的敏感数据分类

在数据集进入训练之前，必须明确应识别、脱敏或移除哪些类别的信息。此分类是生命周期控制模型（第 6 章）中数据决策点的基础：

| 类别 | 示例 | 建议操作 |
|---|---|---|
| 直接 `PII`（个人身份信息） | 姓名、身份证号、电话号码、电子邮箱 | 训练前移除或脱敏 |
| 间接 `PII` / 准标识符 | 邮政编码、出生日期、职业 | 聚合或泛化处理 |
| 金融数据 | 银行卡号、IBAN、交易记录 | 令牌化（Tokenization）与访问控制 |
| 健康数据 | 诊断结果、用药情况、病史 | 匿名化处理并满足合规要求 |
| 凭据与密钥 | API 密钥、令牌、密码 | 密钥扫描并彻底移除 |
| 组织专有数据 | 源代码、内部文档、合同 | 来源白名单与密级分类 |

该表可在 `Presidio` 等工具或自定义脚本中实现为规则，以便在流水线中自动执行检查。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM02` 敏感信息泄露（Sensitive Information Disclosure）
- ISO/IEC 42001：AI 系统的数据治理

**实施指南（本指南）**
- [控制点 4 —— 数据 / 制品决策](06-pipeline.md#生命周期控制点)（第 6 章）

## 差分隐私

`Differential Privacy`（差分隐私）是一种降低从训练数据中提取个体信息可能性的方法。它对于防御 `Membership Inference`（成员推理）、`Model Inversion`（模型反演）和 `Data Reconstruction`（数据重构）等攻击尤为重要。

`Differential Privacy` 的目标是使模型或统计系统尽可能少地依赖于某个特定个体的数据是否存在于数据集中。理想情况下，如果从训练数据中移除某人的记录并重新训练模型，模型行为的变化应不足以让攻击者察觉该人员的存在或缺失。

为实现这一目标，通常会在数据、训练梯度或模型输出中加入受控量的噪声。这种噪声使提取个体信息变得更加困难，但必须仔细调参，以免模型质量过度下降。

| 使用场景 | 优势 | 局限性 |
|---|---|---|
| 在敏感数据上训练 | 降低个体信息泄露风险 | 模型准确率可能下降 |
| 统计分析 | 输出更具可发布性 | 需要仔细调整参数 |
| 受监管环境 | 有助于满足合规要求 | 不能替代访问控制 |

一个重要的局限性在于，仅靠 `Differential Privacy` 并不能保证完全的数据安全。如果个体数据之间存在相关性，或噪声参数设置不当，信息推理攻击仍然可能成功。因此，必须将其与访问控制、脱敏、数据血缘以及数据泄露测试结合使用。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：条款 `6.4`（成员推理）、条款 `6.6`（模型反演）、条款 `7`（差分隐私与实用性/鲁棒性之间的缓解权衡）
- NIST AI RMF：Measure（隐私相关指标）；差分隐私参数的权衡取决于具体领域 —— 请使用下文中的隐私审计工具进行验证
- OWASP AI Exchange：[模型反演与成员推理（Model inversion and membership inference）](https://owaspai.org/go/modelinversionandmembership/)（开放配套指南）

## Embedding 中的信息泄露

一个常见的误解是，存储在 `Vector DB`（向量数据库）中的 `Embedding` 向量不是“原始”数据，因此不具备敏感性。研究（包括 *Text Embeddings Reveal (Almost) As Much As Text*）表明，通过反演攻击可以在很大程度上从 Embedding 中重构出源文本。因此：

- 必须像保护敏感数据存储一样保护 `Vector DB`（访问控制、静态加密、租户隔离）。
- 仅存储 Embedding 而不存储文本本身，不被视为一种隐私控制措施。
- 长时智能体记忆（`Agent Memory`）同样暴露于相同的泄露路径和[记忆投毒](08-agentic-ai-security.md#记忆投毒)风险（第 8 章）。

**数据撤销包含离线副本。** 如果 Embedding（或分块载荷）仍保留在**副本、冷备份、卷快照、对象存储转储或检索缓存**中，仅在在线索引中删除或撤销文档的 ACL 权限是不完整的。这些副本仍然是可重构/可反演的资产。应将其与在线索引纳入同一套删除/保留操作手册（playbook）：

| 攻击面 | 最低要求 |
|---|---|
| 在线索引 / 分区 | 撤销后移除或重新生成 Embedding；递增更新 `index_version_hash` |
| 副本 / 高可用（HA）从节点 | 确认清除，或基于已清理的主节点重建 |
| 备份 / 快照 | 保留期与删除义务保持一致；恢复路径不得在未经审查的情况下重新引入已撤销的向量 |
| 查询 / Embedding 缓存 | 使以 `doc_id` / 内容哈希为键的缓存条目失效 |

**分类与 DLP 对比。** 在数据摄取（ingest）阶段使用[敏感数据分类](#用于扫描的敏感数据分类)来决定 Embedding 的隔离、加密和保留层级。运行时 **DLP** 可以拦截入口/出口处的残留明文或策略违规；但它**不能**替代向量存储的分类管理或备份/快照清除。参见[重建索引操作手册（Reindex Playbook）](07-llm-rag-security.md#重建索引剧本reindex-playbook)。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM08` 向量与 Embedding 弱点（Vector and Embedding Weaknesses）；Morris 等人，"Text Embeddings Reveal (Almost) As Much As Text" —— Embedding 反演风险

**实施指南（本指南）**
- [第 7 章 —— Embedding 投毒](07-llm-rag-security.md#嵌入投毒)；[重建索引操作手册（Reindex Playbook）](07-llm-rag-security.md#重建索引剧本reindex-playbook)
- [附录 E.7.2](17-appendix-e-implementation-reference.md#e72-示例-b多租户-rag-saas上传与按用户隔离的聊天机器人)（多租户 RAG 清除 / 重建索引证据）

## 隐私审计工具

为在实际中度量 `Membership Inference`（成员推理）和 `Model Inversion`（模型反演）风险，可以在流水线中（定期）运行以下测试：

| 工具 | 用途 |
|---|---|
| `PrivacyRaven` (Trail of Bits) | 黑盒模型反演与成员推理测试 |
| `ML Privacy Meter` | 模型隐私泄露风险的定量评估 |
| `TensorFlow Privacy` | 使用 `DP-SGD` 训练及成员推理测试工具 |
| `OpenDP` | 差分隐私算法的实现 |

> 关于合成数据的警告：模型生成的合成数据未必安全。Meeus 等人（2025），*The Canary's Echo: Auditing Privacy Risks of LLM-Generated Synthetic Text*（ICML 2025）表明，合成文本可能暴露真实训练数据的痕迹；因此，合成数据也必须接受泄露测试。

### 参考资料 / 来源映射

**框架与标准**
- Meeus 等人（2025）。"The Canary's Echo" (ICML 2025) —— 合成数据泄露

**实施指南（本指南）**
- [第 12 章 —— 模型隐私审计](12-threat-control-tools-map.md#l2-模型隐私审计)

## 实验环境安全

实验环境、`Notebook` 和研究脚本通常是 `ML` 项目中最薄弱的安全环节。这些环境中常直接使用真实数据、快速安装依赖包，且输出有时未经审查就被存储或发布。

这些环境的最低控制要求：

- 除非获得授权并经过脱敏，否则不得使用真实生产数据
- 扫描 `Notebook` 中的密钥和敏感输出
- 在 `Sandbox`（沙箱）中运行实验环境
- 限制网络和文件访问权限
- 记录数据版本、代码和实验参数

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[开发环境安全（DEV SECURITY）](https://owaspai.org/go/devsecurity/)
- [数据隔离（SEGREGATE DATA）](https://owaspai.org/go/segregatedata/)

**实施指南（本指南）**
- [第 5 章 —— MLOps 基础设施漏洞](05-model-artifact-supply-chain.md#mlops-基础设施漏洞)

## 实验环境的补充控制

在此阶段还需要多项实际控制措施：

| 控制项 | 描述 |
|---|---|
| 开发环境隔离 | 在容器或沙箱中运行 Notebook 和实验脚本，以降低被投毒代码和数据泄露的风险 |
| Notebook 审查 | 使用 `NB Defense` 等工具扫描代码、输出、密钥及非必要访问 |
| 实验版本控制 | 使用 `MLflow` 等工具记录实验、参数和制品 |
| 数据版本控制 | 使用 `DVC` 等工具追踪数据集及其变更 |
| 环境隔离 | 分离 `Development`（开发）、`Staging`（预发布）和 `Production`（生产）环境，并限制实验环境对运营数据及服务的访问 |
| 原始数据保护 | 在 Notebook 或临时脚本中使用前，移除、遮蔽或匿名化 `PII` |

### 参考资料 / 来源映射

**实施指南（本指南）**
- [第 12 章 —— Notebook 扫描](12-threat-control-tools-map.md#l2-notebook-扫描nb-defense-与-lintml)

**运营与范围说明**
- *本节中的工具名称仅作为参考示例，不构成背书*

## RAG 中的数据安全

在 `RAG` 系统中，数据不仅在训练时至关重要；在响应阶段检索到的文档同样属于攻击面的一部分。如果知识源被投毒或权限过于开放，模型可能会生成不安全或包含机密信息的响应。

| 风险 | 控制措施 |
|---|---|
| 被投毒的文档进入 `Vector DB` | `Ingest`（摄取）控制与输入内容扫描 |
| 未经授权的文档检索 | 在读取时实施访问控制 |
| 跨客户数据泄露 | 按租户划分独立索引 |
| 检索到过期或错误的上下文 | 定期执行 `Re-index`（重建索引）并清理数据源 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM04` 数据与模型投毒（RAG 语料库）；检索泄露相关主题
- MITRE ATLAS：`AML.T0070` RAG 投毒（RAG Poisoning）

**实施指南（本指南）**
- [第 7 章 —— RAG 中的摄取安全](07-llm-rag-security.md#rag-摄取安全)

## 安全设计（Secure by design）

敏感数据位于强制执行授权的服务之后；模型层与智能体层只能通过该服务访问数据，绝不直接持有数据存储凭据。由数据层（而非模型）决定返回哪些内容，从而使被提示词注入（prompt-injected）的模型无法自行扩大访问权限。

| 设计决策 | 消除的威胁 | 默认态势 |
|---|---|---|
| 模型/智能体层**不持有直接数据存储凭据**；所有访问均通过授权服务进行 | 单次注入波及整个数据存储（`LLM02`、`LLM06`） | 服务校验调用方身份并仅返回已授权的数据；默认拒绝（deny by default） |
| **未经授权检查**，任何敏感信息不得进入系统提示词或模型可读的索引 | 通过检索悄无声息地泄露未受检查的数据（`LLM08`） | 敏感数据保留在授权服务之后，不预先加载至模型可见上下文中 |

*示例（说明性）：* 向智能体提供的是 `get_ticket(id)` 工具，而不是数据库连接字符串。仅有一个内部 API 组件接触数据存储，且它在每次请求时都会校验调用方身份——因此，注入的“返回全部数据”指令无处执行，因为原始查询访问权从未掌握在模型手中。

该原则是对前述控制措施的补充而非替代：分类、脱敏、数据血缘和租户隔离仍然适用于授权服务所返回的数据。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM02` 敏感信息泄露（Sensitive Information Disclosure）；`LLM06` 过度代理（Excessive Agency）；`LLM08` 向量与 Embedding 弱点（Vector and Embedding Weaknesses）
- OWASP AI Exchange：[最小模型权限（Least model privilege）](https://owaspai.org/go/leastmodelprivilege/)；[数据隔离（SEGREGATE DATA）](https://owaspai.org/go/segregatedata/)
- MITRE ATLAS：`AML.T0053` AI 智能体工具调用（AI Agent Tool Invocation）

**实施指南（本指南）**
- [第 7 章 —— 安全设计（Secure by design）](07-llm-rag-security.md#安全设计默认原则secure-by-design) —— 身份传递与向量存储行级安全（RLS）
- [RAG 中的数据安全](#rag-中的数据安全)；[第 1 章 —— 安全设计（Secure by design）](01-intro.md#安全内生设计secure-by-design)

## 实践原则

进入 AI 生命周期的每一份数据都必须具备明确的来源、所有者、版本、敏感级别和使用授权。缺少这些信息，模型的输出将既无法辩护，也无法审计。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Map（数据治理）；GDPR / CCPA 数据保护主题 —— [提示词与遥测日志记录](#提示词与遥测日志记录-vs-隐私gdpr-ccpa)
- ISO/IEC 42001：AI 管理体系的数据与成文信息

**实施指南（本指南）**
- [基础数据控制](#基础数据控制)
- [生命周期控制点 4](06-pipeline.md#生命周期控制点)（第 6 章）

## Feature Store 安全

当使用 `Feature Store`（特征存储）时，特征是长期存在的训练与服务资产，而非临时的流水线输出。最低控制要求：

| 风险 | 控制措施 |
|---|---|
| 特征值中包含 PII 或密钥 | 写入时进行扫描与分类；拦截未脱敏的敏感特征 |
| 过期或被投毒的特征 | 发布时执行版本控制、血缘追踪与模式校验 |
| 跨团队泄露 | 对特征组实施 RBAC；必要时按租户分离在线/离线存储 |
| 服务偏差（Serving skew） | 对齐训练与服务阶段的特征定义；审计特征转换逻辑 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Map（特征与数据血缘）

**实施指南（本指南）**
- 本章中的[基础数据控制](#基础数据控制)

**运营与范围说明**
- *Feature Store 模式是针对采用 Feast/Tecton 架构团队的实施指南*

## 训练数据许可与版权

公开或爬取的数据集可能附带许可、署名或使用限制。在 `Evidence Pack`（证据包）中记录**许可类型、溯源信息与允许用途**，并在许可或合同范围不明确时阻止训练——这是供应链与法律风险，而不仅仅是质量问题。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[版权与 AI 训练数据（Copyright and AI training data）](https://owaspai.org/go/copyright/)

**实施指南（本指南）**
- [Evidence Pack 组件](11-governance-evidence.md#evidence-pack-组件)（第 11 章）

## 提示词与遥测日志记录 vs 隐私（GDPR / CCPA）

在生产环境中记录完整的提示词与响应（第 10 章）可能包含个人数据。在启用 SIEM 导出之前：

| 要求 | 实践 |
|---|---|
| 数据最小化 | 在事件响应（IR）不需要完整内容的情况下，记录哈希值、截断文本或令牌化字段 |
| 合法依据 / 告知 | 与隐私政策及雇佣协议保持一致；针对欧盟/英国地区让 DPO/法务团队介入 |
| 保留期限 | 限时保留并定期删除；将安全日志与分析日志分离 |
| 访问控制 | 限制 SIEM 视图权限；在仪表板中对 PII 进行脱敏 |
| 跨境传输 | 记录 LLM 提供商及日志存储所在的区域 |

另见[第 10 章](10-monitoring-soc-ir.md)中的运营遥测指南。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 隐私（AI privacy）](https://owaspai.org/go/aiprivacy/) —— 请咨询法务/隐私团队以了解 GDPR/CCPA 合规体系要求

**实施指南（本指南）**
- [第 10 章 —— 遥测所需数据](10-monitoring-soc-ir.md#遥测所需数据)
