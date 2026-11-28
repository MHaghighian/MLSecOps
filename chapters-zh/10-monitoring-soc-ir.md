# 第 10 章：监控、SOC 与事件响应

## AI 系统中的监控

AI 监控不仅仅是检查正常运行时间或延迟。还必须观测模型行为、数据、提示词、工具、输出、漂移以及安全事件。

`MLSecOps` 中的监控必须同时覆盖三个层面：

| 层面 | 示例指标 |
|---|---|
| `Model Performance Monitoring`（模型性能监控） | `Accuracy`（准确率）、质量指标、延迟、`P95/P99`、吞吐量、错误率、CPU/GPU/内存消耗 |
| `Data Health Monitoring`（数据健康监控） | `Data Drift`（数据漂移）、`Concept Drift`（概念漂移）、`Schema Deviation`（模式偏差）、缺失值、数据分布变化与用户行为模式 |
| `Security Monitoring`（安全监控） | `Prompt Injection`（提示词注入）、`Jailbreak`（越狱）、`Tool Abuse`（工具滥用）、影子 AI（Shadow AI）出站流量、MCP 工具调用异常、`Model Extraction`（模型提取）、`RAG Poisoning`（RAG 投毒）、`Memory Poisoning`（记忆投毒）、`Context Poisoning`（上下文投毒）以及异常的用户或智能体（Agent）行为 |

```mermaid
flowchart TB
    Monitoring[AI Monitoring] --> Perf[Model Performance]
    Monitoring --> Data[Data Health and Drift]
    Monitoring --> Security[Security Monitoring]
    Security --> SOC[SIEM and SOC]
    SOC --> IR[Incident Response]
```

![](../assets/diagrams/10-monitoring-soc-ir_01.png)

*图 - MLSecOps 必须同时观测的三个监控层面：模型性能、数据健康与安全。*

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 7 条（日志记录、监控、限流、生命周期连续性）与第 6 条危害情形（`6.2–6.10`）
- NIST AI RMF：Measure（测量）/ Manage（管理）
- MITRE ATLAS：`AML.T0051`、`AML.T0053`、`AML.T0070`、`AML.T0080`、`AML.T0110`
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)（开放配套资源）

**实施指南（本指南）**
- [安全测试的三大类别](06-pipeline.md#三类安全测试)（第 6 章）

## 遥测所需数据

| 数据 | 重要性原因 |
|---|---|
| `Prompt`（提示词） | 分析提示词注入与滥用 |
| `Response`（响应） | 审查数据泄露与不安全输出 |
| `Session ID`（会话 ID） | 重建交互路径 |
| `Trace ID`（追踪 ID） | 跨服务关联事件 |
| `Model Version`（模型版本） | 识别受损版本 |
| `Tool Call`（工具调用） | 审查工具滥用 |
| `Retrieval Event`（检索事件） | 分析 RAG 中的泄露或投毒 |
| `Policy Decision`（策略决策） | 审查允许或拦截原因 |
| `Guardrail Decision`（护栏决策） | 审查由哪项控制放行、拦截或脱敏了输入或输出 |
| `User Identity`（用户身份） | 访问与用户行为分析 |
| `Access Context`（访问上下文） | 重建用户访问级别、租户、角色与请求来源 |
| `Authentication Event`（认证事件） | 分析登录、令牌与认证状态 |
| `Authorization Event`（授权事件） | 审查授权与访问决策 |
| `Hyperparameter / Config Snapshot`（超参数/配置快照） | 重建与模型版本绑定的训练或运行时设置（Cyber AI Profile `PR.PS-01`、`RS.AN-07`） |
| `Dataset Version`（数据集版本） | 将事件与发布绑定到确切的训练或索引数据修订版 |

> **隐私：** 完整的提示词/响应日志记录可能包含个人数据（GDPR、CCPA）。应实施数据最小化、保留期限限制、访问控制及法律审查——参见[第 4 章](04-data-security-privacy.md)。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)
- NIST IR 8596 iprd：Cyber AI Profile —— 监控与事件元数据主题（`DE.CM`、`RS.AN-07`）

**实施指南（本指南）**
- [第 4 章 - 提示词与遥测日志记录](04-data-security-privacy.md#提示词与遥测日志记录-vs-隐私gdpr-ccpa)
- [AI 流量分类与注册表监控](#ai-流量分类与注册表监控)

## AI 流量分类与注册表监控

Cyber AI Profile（NIST IR 8596 初步草案）敦促组织将 AI 相关流量与普通用户及定时任务（cron）流量分离开来，以便 SOC 能够对不良事件进行归因。用于 SIEM 标记的实用四分类法（`ID.AM-03` 考量因素）：

| 流量类别 | 示例 | 重要性原因 |
|---|---|---|
| 内部人工流量 | 分析师浏览器、经批准的 IDE、运维人员控制台 | 建立用户行为基线并发现影子 AI（Shadow AI） |
| 内部传统自动化流量 | 不含 LLM 调用的 Cron、批处理 ETL、CI 运行器 | 将计划任务与智能体循环区分开来 |
| 内部 AI 发起流量 | 智能体（Agent）、工具代理（Tool Broker）、RAG 检索器、调用工具或 Web 的模型 | 检测自主爆炸半径与工具滥用 |
| 外部流量 | 合作伙伴、公共客户端、第三方 API | 较难区分人工与机器人，但仍为边界告警所必需 |

同时应对**模型注册表与数据源**路径（拉取/推送、异常标签、未签名制品）进行插桩监控。供应链攻击往往在生产环境中模型行为显现异常之前，就先表现为异常的注册表或数据集流量（`DE.CM-01`、`DE.CM-09`）。

### 参考资料 / 来源映射

**框架与标准**
- NIST IR 8596 iprd：Secure Focus Area —— `ID.AM-03`、`DE.CM-01`、`DE.CM-09` 示例考量因素
- MITRE ATLAS：[第 12 章](12-threat-control-tools-map.md)中的运行时/供应链技术映射

**实施指南（本指南）**
- [遥测所需数据](#遥测所需数据)
- [SIEM 示例场景](#siem-示例场景)
- [第 11 章 —— Cyber AI Profile](11-governance-evidence.md#nist-网络-ai-配置文件csf-映射)

## SOC 集成

AI 事件绝不能脱离组织的安全视图而孤立管理。AI 日志与告警必须接入 `SIEM`、`SOAR`、事件管理系统以及威胁狩猎流程。

| 工具或能力 | 应用 |
|---|---|
| `SIEM` | 日志收集与关联分析 |
| `SOAR` | 事件响应自动化 |
| `Threat Intelligence`（威胁情报） | 攻击分析富化 |
| `Case Management`（工单/案件管理） | 事件案件管理 |
| `Threat Hunting`（威胁狩猎） | 发现隐藏攻击模式 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（事件可见性）
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)

**实施指南（本指南）**
- [AI 系统中的监控](#ai-系统中的监控)
- [遥测所需数据](#遥测所需数据)

## 检测工程

仅有日志记录是不够的。必须针对特定的 AI 行为定义威胁检测规则。

可检测的示例情形：

- `Prompt Injection`（提示词注入）增加
- `Jailbreak`（越狱）尝试
- 异常 `Tool Call`（工具调用）速率
- 模型提取（Model Extraction）尝试
- 对敏感文档的访问增加
- `Retrieval`（检索）中的可疑模式
- 包含敏感数据的输出
- 异常智能体（Agent）行为
- `Agent Misbehavior`（智能体不当行为）
- `Excessive Tool Invocation`（过度工具调用）
- `Suspicious Retrieval Activity`（可疑检索活动）
- 智能体权限提升

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：[使用 MITRE ATLAS 进行威胁分析](#使用-mitre-atlas-进行威胁分析)中的技术
- OWASP LLM Top 10 (2025)：`LLM01`、`LLM06`
- OWASP Agentic：`ASI02`

**实施指南（本指南）**
- [SIEM 示例场景](#siem-示例场景)
- [附录 A 威胁参考卡](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)（第 15 章）

## 使用 MITRE ATLAS 进行威胁分析

在分析 AI 事件时，`MITRE ATLAS` 可以成为 SOC、蓝队与红队的通用语言。主要的威胁—控制映射位于[第 12 章](12-threat-control-tools-map.md)；本表为面向 SOC 的子集。包含 MCP 与影子 AI（Shadow AI）行在内的完整威胁—控制参考参见[第 15 章附录 A](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)。MITRE 技术摘要参见[第 15 章附录 B](15-conclusion-appendix.md#附录-bmitre-atlas-映射)。

> 权威出处：[第 12 章映射](12-threat-control-tools-map.md) / [第 11 章影子 AI](11-governance-evidence.md#影子-ai-治理)（此处展示子集）。请保持同步。

| 威胁 | ATLAS 技术 | ID |
|---|---|---|
| `Prompt Injection`（提示词注入） | `LLM Prompt Injection` | `AML.T0051` |
| `Jailbreak`（越狱） | `LLM Jailbreak` | `AML.T0054` |
| `Data Poisoning`（数据投毒） | `Poison Training Data` | `AML.T0020` |
| `Model Extraction`（模型提取） | `Exfiltration via AI Inference API` | `AML.T0024` |
| `RAG Poisoning`（RAG 投毒） | `RAG Poisoning` | `AML.T0070` |
| `Memory Poisoning`（记忆投毒） | `AI Agent Context Poisoning` | `AML.T0080` |
| `Tool Abuse`（工具滥用） | `AI Agent Tool Invocation` | `AML.T0053` |
| `LLM Data Leakage`（LLM 数据泄露） | `LLM Data Leakage` | `AML.T0057` |
| `Agent-tool Exfiltration`（智能体工具数据外泄） | `Exfiltration via AI Agent Tool Invocation` | `AML.T0086` |
| `AI Reconnaissance`（AI 侦察） | `Discover AI Agent Configuration` | `AML.T0084` |
| `Shadow MCP / Tool Poisoning`（影子 MCP / 工具投毒） | 相关：`AML.T0110` AI Agent Tool Poisoning | — |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：上表中的技术 - [附录 B](15-conclusion-appendix.md#附录-bmitre-atlas-映射)
- OWASP LLM Top 10 / Agentic 映射：[第 12 章](12-threat-control-tools-map.md#mitre-atlas-映射)

**实施指南（本指南）**
- [附录 A 威胁参考卡](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)

## SIEM 示例场景

> 权威出处：[第 12 章映射](12-threat-control-tools-map.md) / [第 11 章影子 AI](11-governance-evidence.md#影子-ai-治理)（此处展示子集）。请保持同步。

| 场景 | 检测流程 | 可观测指标 |
|---|---|---|
| `Prompt Injection`（提示词注入）尝试 | 用户发送可疑提示词，网关拦截该请求，SIEM 按用户/会话统计拦截次数。 | 被拦截提示词数量、越狱尝试、拦截率占总请求数的比例 |
| 工具滥用 | 智能体（Agent）以异常频率调用多个或敏感工具，SIEM 分析使用的多样性与调用量。 | 工具调用次数、所使用工具数量、错误率、敏感工具访问情况 |
| 影子 AI（Shadow AI）/ 消费级 LLM | CASB 或代理检测到来自企业身份的向 `chat.openai.com`、`claude.ai` 或个人 API 端点的批量上传或持续流量 | 流向 AI SaaS 域名的出站流量、向个人租户的 OAuth 授权、粘贴事件上的 DLP 命中 —— [第 11 章](11-governance-evidence.md#影子-ai-治理) |
| MCP 模式跑路（Rug-pull） | 网关记录到已注册 MCP 服务器的 `tools/list` 哈希发生变化；Agent Scan 差异告警 | 工具模式（Schema）哈希不匹配、未经重新同意出现新工具、MCP09 影子服务器发现 —— [第 7 章](07-llm-rag-security.md#模型上下文协议mcp安全) |
| GPU / 推理异常 | Falco 或 GPU 遥测在推理节点上显示加密货币挖矿或意外进程 | GPU 利用率飙升但无匹配的请求量、推理 Pod 中出现 shell —— [第 16 章](16-kubernetes-deployment-reference.md) |

阈值必须基于来自预发布（staging）或生产环境的真实基线来设定。没有基线的固定阈值既会产生大量误报，也可能掩盖真实的攻击。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0051`、`AML.T0053`、`AML.T0054`、`AML.T0110`（MCP 工具投毒）
- OWASP MCP Top 10：`MCP09` 影子 MCP 服务器

**实施指南（本指南）**
- [影子 AI 治理](11-governance-evidence.md#影子-ai-治理)（第 11 章）
- [MCP 安全](07-llm-rag-security.md#模型上下文协议mcp安全)（第 7 章）

## 示例攻击链

```mermaid
flowchart LR
    A[Prompt Injection] --> B[Tool Abuse]
    B --> C[Unauthorized Access]
    C --> D[Data Exfiltration]
```

![](../assets/diagrams/10-monitoring-soc-ir_02.png)

*图 - 示例 AI 攻击链，展示事件如何沿着运行时监控必须检测的阶段逐步演进。*

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：[第 12 章](12-threat-control-tools-map.md#mitre-atlas-映射)中的杀伤链模式
- OWASP AI Exchange：[Threats overview](https://owaspai.org/go/threatsoverview/)

**实施指南（本指南）**
- [事件响应](#事件响应)
- [事件发生后的前 30 分钟](#事件发生后的前-30-分钟)

## 事件响应

AI 中的事件响应除了涵盖服务与基础设施外，还必须覆盖模型与数据。可能需要回滚模型、清理索引、删除智能体（Agent）记忆或审查训练数据。

| 场景 | 初始处置动作 |
|---|---|
| 模型输出导致的数据泄露 | 中断输出路径、审查日志、启用 DLP |
| RAG 污染 | 移除被投毒的文档、重建索引、审查访问权限 |
| 智能体（Agent）工具滥用 | 禁用工具、审查追踪记录、要求人工审批 |
| 被投毒或植入后门的模型 | 回滚到上一个已签名的模型 |
| 对抗性漂移 | 停止自动再训练并进行人工数据审查 |
| 攻击性/失控智能体 | 触发紧急终止开关（kill-switch）；冻结工具白名单；保留追踪记录；模型回滚 |

### 主动防御说明（新兴）

被动网关日志能够捕获许多 MCP 模式跑路和工具滥用激增，但**攻击性 AI 智能体**（针对您资产环境的自动化攻击者）可能需要有针对性的欺骗与遏制策略。研究型的**上下文炸弹（Context Bombs）**/ 蜜罐提示词（Honeyprompt）模式旨在消耗攻击者算力并暴露其意图——应将其视为**新兴（Emerging）**且需经过法律/伦理审查的技术，绝不能替代意图门控（Intent Gate）、出站控制或终止开关。务必将其与成文的**模型/索引回滚**剧本以及可供 SIEM 消费的智能体遥测（工具调用图、模式哈希差异、目标地址异常）结合使用。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（事件响应）
- ISO/IEC 42001：事件与监控主题（管理体系）

**实施指南（本指南）**
- [附录 E.5 - 运维剧本](17-appendix-e-implementation-reference.md#e5-运维剧本)
- [作为内部威胁的智能体](08-agentic-ai-security.md#智能体作为内部威胁而不仅是受害者)（第 8 章）

## 误报管理

在 AI 系统中，用户与智能体（Agent）的行为具有多样性，简单的规则会产生大量误报。误报管理必须成为 SOC 运维的常态化组成部分。

| 控制项 | 目标 |
|---|---|
| 定期基线 | 收集 2 至 4 周的正常流量以设定真实阈值 |
| `Context-Aware Severity`（上下文感知严重性） | 基于完整会话行为而非单一事件来设定告警严重级别 |
| 反馈闭环 | 利用 SOC 分析师的反馈来优化规则 |
| 用例分段 | 为内部用户、公共 API 与智能体（Agent）分别制定规则 |
| 临时抑制 | 在受控部署或维护期间减少不必要的告警 |

规则改进周期应包括：告警生成、SOC 审查、真/误报标注、规则优化、新版本发布以及重新监控。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure（监控有效性）
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)

**实施指南（本指南）**
- [检测工程](#检测工程)
- [第 2 天运维](#第-2-天运维)

## 事件响应 SLA

| 级别 | 示例事件 | 确认响应 | 遏制 | 事后复盘（Postmortem） |
|---|---|---|---|---|
| `P1 Critical` | 正在发生的数据泄露、恶意工具执行或成功的智能体滥用 | **目标：** 15 分钟（根据团队规模、时区和值班模式调整） | **目标：** 1 小时 | 强制要求，最多 5 个工作日 |
| `P2 High` | 反复绕过尝试、越狱或可疑的对抗性漂移 | 1 小时 | 4 小时 | 建议执行 |
| `P3 Medium` | 拦截率飙升或无泄露证据的异常 | 4 小时 | 1 个工作日 | 若反复出现则执行 |
| `P4 Low` | 单次拦截或内部测试 | 1 个工作日 | 无需 | 可选 |

事件的严重级别必须基于对机密性、完整性和可用性的实际影响来确定——而不仅仅是告警数量。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001：事件与监控主题（管理体系）
- EU AI Act：第 72 条上市后监控（高风险邻接）

**实施指南（本指南）**
- [事件响应](#事件响应)
- [附录 E.5 - 运维剧本](17-appendix-e-implementation-reference.md#e5-运维剧本)

**运维与范围说明**
- *示例 SLA 目标为运维参考示例；请根据团队规模、时区与值班模式进行调整*

## 事件分析所需证据

| 制品 | 目标 |
|---|---|
| `Prompt Trace`（提示词追踪） | 重建攻击者交互 |
| `Response Trace`（响应追踪） | 分析模型响应 |
| `Model Version Snapshot`（模型版本快照） | 识别确切的模型版本 |
| `Dataset Version / Lineage`（数据集版本/血缘） | 确定当时上线的是哪一个训练或 RAG 索引修订版（Cyber AI Profile `RS.AN-07`） |
| `Hyperparameter / Config Record`（超参数/配置记录） | 与该模型修订版绑定的训练与运行时设置 |
| `Conversation Evidence`（对话证据） | 完整会话分析 |
| `Tool Invocation Logs`（工具调用日志） | 审查智能体（Agent）动作与多智能体调用链 |
| `Session ID / Trace ID`（会话 ID / 追踪 ID） | 关联事件 |
| `Evidence Pack` | 防篡改证据留存 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（事件文档记录）
- NIST IR 8596 iprd：`RS.AN-07` 事件数据/元数据完整性与来源追溯（数据集、超参数）
- EU AI Act：第 12 条记录保存（高风险邻接）
- ISO/IEC 42001：事件的成文信息

**实施指南（本指南）**
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [遥测所需数据](#遥测所需数据)

## 事件发生后的前 30 分钟

1. `Snapshot`（快照）：记录提示词、响应、工具调用、模型版本、会话 ID（session id）和追踪 ID（trace id）。
2. `Containment`（遏制）：禁用高风险工具、可疑智能体（Agent）或受损端点。
3. `Verify`（验证）：检查模型签名、制品完整性以及最新的部署或持续测试（CT）。
4. `Rollback`（回滚）：恢复到上一个已签名并获批准的版本。
5. `Timeline`（时间线）：记录时间与处置动作，用于事后复盘（postmortem）。

如果没有初始快照，许多 AI 事件的分析在实践中将无法进行。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（遏制与恢复）
- MITRE ATLAS：[第 12 章](12-threat-control-tools-map.md#mitre-atlas-映射)中的事件技术映射

**实施指南（本指南）**
- [附录 E.5 - 运维剧本](17-appendix-e-implementation-reference.md#e5-运维剧本)
- [事件响应](#事件响应)

## 第 2 天运维

| 运维项 | 目标 |
|---|---|
| `Secret Rotation`（密钥轮换） | 降低凭据泄露风险 |
| `Agent Permission Review`（智能体权限审查） | 移除陈旧或不必要的访问权限 |
| `Embedding Cleanup`（嵌入清理） | 降低 RAG 中的泄露风险 |
| `Prompt Template Review`（提示词模板审查） | 防止漂移与绕过 |
| `Prompt Trace Retention Review`（提示词追踪保留审查） | 控制隐私风险与日志体量 |
| `Model Retirement`（模型退役） | 移除过时模型与制品 |
| `SIEM Rule Tuning`（SIEM 规则调优） | 减少误报 |

许多事件源于部署后的疏于维护，而不仅仅是模型本身的弱点。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（持续运维）
- OWASP AI Exchange：[Continuous validation](https://owaspai.org/go/continuousvalidation/)

**实施指南（本指南）**
- [生命周期控制点 10](06-pipeline.md#生命周期控制点)（第 6 章）
- [误报管理](#误报管理)

## 安全指标

| 指标 | 应用 |
|---|---|
| 提示词注入率 | 度量攻击尝试 |
| 护栏拦截率 | 衡量运行时控制的健康状况 |
| 敏感工具调用次数 | 检测滥用行为 |
| 敏感文档检索率 | 检测潜在泄露 |
| 漂移评分（Drift Score） | 检测数据行为变化 |
| 回滚次数 | 度量模型发布稳定性 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure / Manage
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)

**实施指南（本指南）**
- [智能体安全指标](08-agentic-ai-security.md#智能体安全指标)（第 8 章）
- [保障指标](11-governance-evidence.md#保证指标)（第 11 章）

## SOC 控制优先级

| 级别 | 控制项 |
|---|---|
| `MUST`（必须） | 运行时遥测；工具日志记录；模型版本追踪；事件应急手册（runbook）；**以及**具备隐私保护意识的提示词/响应处理（最小化 / 脱敏 / 保留期限 / 访问控制 —— [第 4 章](04-data-security-privacy.md#提示词与遥测日志记录-vs-隐私gdpr-ccpa)）。在法律或政策禁止的情况下，将完整原始提示词写入 SIEM **并非**一刀切的强制要求（MUST） |
| `SHOULD`（应当） | 检测规则、关联规则、SLA 与威胁狩猎 |
| `ADVANCED`（进阶） | 完整的 `MITRE ATLAS` 映射、借助 `SOAR` 实现自动化、行为分析与自动化响应 |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：[使用 MITRE ATLAS 进行威胁分析](#使用-mitre-atlas-进行威胁分析)中的面向 SOC 的子集
- NIST AI RMF：Map / Measure / Manage（分级控制）

**实施指南（本指南）**
- [成熟度路线图](14-maturity-roadmap.md)（第 14 章）
- [如果只能实施三项 SOC/运行时控制](#如果只能实施三项-soc运行时控制)

## 如果只能实施三项 SOC/运行时控制

1. 将统一遥测（工具调用、模型版本、追踪 ID 以及符合隐私安全的提示词/响应字段）发送至 SIEM —— 参见[遥测所需数据](#遥测所需数据)与[第 4 章隐私内容](04-data-security-privacy.md#提示词与遥测日志记录-vs-隐私gdpr-ccpa)。
2. 至少配置一条针对提示词注入和工具滥用的检测规则，并配套误报处理流程。
3. 制定包含快照、遏制与回滚在内的事件应急手册（runbook）。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)
- MITRE ATLAS：`AML.T0051`、`AML.T0053` 检测重点

**实施指南（本指南）**
- [事件发生后的前 30 分钟](#事件发生后的前-30-分钟)
- [事件分析所需证据](#事件分析所需证据)

**运维与范围说明**
- *面向资源受限团队的最小可行 SOC 三元组；随着成熟度提升，逐步扩展完整的 SIEM 关联分析与 MITRE ATLAS 覆盖范围。*

## 实践原则

如果在 `Runtime`（运行时）看不到 AI 的行为，就无法管理其安全。监控必须从第一天起就作为设计的一部分——而不是部署后的附加功能。有关智能体专属 KPI（工具策略拦截、异常率、MTTR），参见[第 8 章 —— 智能体安全指标](08-agentic-ai-security.md#智能体安全指标)。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure / Manage（运行时可见性）
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)

**实施指南（本指南）**
- [生命周期控制点 10](06-pipeline.md#生命周期控制点)（第 6 章）
- [智能体安全指标](08-agentic-ai-security.md#智能体安全指标)（第 8 章）

## 实践总结

- 仅靠 `Pipeline Security`（流水线安全）是不够的；必须持续监控运行时。
- `Runtime Telemetry`（运行时遥测）是 AI 安全运营的基础。
- 检测规则必须基于真实基线进行调优。
- 误报管理是 SOC 运维的常态化组成部分。
- `Day-2 Operations`（第 2 天运维）与部署本身同样重要。
- AI 事件响应的成败很大程度上取决于初始快照的质量。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Measure / Manage（运行时可见性）
- OWASP AI Exchange：[MONITOR USE](https://owaspai.org/go/monitoruse/)

**实施指南（本指南）**
- [实践原则](#实践原则)
- [AI 系统中的监控](#ai-系统中的监控)
