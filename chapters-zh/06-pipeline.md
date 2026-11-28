# 第 6 章：MLSecOps 生命周期控制模型

> **文件名说明：** 本章为保持链接稳定性而存储为 `06-pipeline.md`。其内容阐述的是**生命周期控制模型**，而非具体的 CI/CD 流水线参考实现。

## 控制模型目标

`MLSecOps` 生命周期控制模型定义了在 AI 系统生命周期的各个阶段中，应当在何处开展安全决策、证据收集和评审活动。其目标是确保任何模型、数据、提示词模板、`RAG` 索引、智能体配置或其他 AI `Artifact`（产物），在未经过基于风险的适当控制并具备可审计证据之前，都不得进入运行环境。

本章**并非** CI/CD 参考实现。它描述的是与具体实现无关的控制点（Control Point），组织可以通过 MLOps 平台、CI/CD、人工审批工作流、托管 AI 服务治理，或上述机制的组合来落地这些控制点。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：跨 Map / Measure / Manage 的全生命周期治理
- ISO/IEC 42001：AI 管理体系生命周期控制

**实施指南（本指南）**
- [生命周期控制点](#生命周期控制点)
- [黄金法则](#黄金法则)

## 控制模型概览

该模型从前置的 `Planning`（规划）和 `Threat Modeling`（威胁建模）开始，随后定义了从变更发起至存储与监控的十个生命周期控制点。**并非每个控制点都是阻断门禁（Blocking Gate）。** 某些控制点负责产出证据；另一些则代表明确的发布决策。具体的自动化程度取决于组织的成熟度与架构。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：Clause 5（`5.1` 基于风险的控制与红队测试）、Clause 7（全生命周期中的防护措施连续性与缓解措施交互影响）、Annex A
- [OpenSSF Secure MLOps 白皮书（2025）](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf)：生命周期可视化基线
- NIST AI RMF：跨生命周期阶段的集成风险管理

**实施指南（本指南）**
- [前置条件：规划与威胁建模](#前置条件规划与威胁建模)
- [生命周期控制点](#生命周期控制点)

## 前置条件：规划与威胁建模

在批准发布、重训练、索引变更、托管模型配置变更或智能体/工具变更之前，必须先完成以下活动；否则后续决策点将缺乏精确的评判标准：

- 精确界定系统范围，包括数据、模型、API、`RAG`、智能体、**MCP 服务器**以及 **Shadow AI** 使用情况（参见[第 2 章攻击面](02-scope-risk-threat-model.md#攻击面矩阵)）
- 使用 `OWASP ML/LLM Top 10` 和 `MITRE ATLAS` 进行威胁建模
- 选择强制性控制措施与可接受的风险水平
- 在 `Evidence Pack` 中对威胁建模输出进行版本化记录

### 参考资料 / 来源映射

**框架与标准**
- OWASP ML Top 10（草案）与 OWASP LLM Top 10（2025）：威胁识别基线
- MITRE ATLAS：面向 AI 专属攻击的技术映射
- NIST AI RMF：Map 功能（上下文、参与方与风险）

**实施指南（本指南）**
- [攻击面矩阵](02-scope-risk-threat-model.md#攻击面矩阵)（第 2 章）
- [威胁态势](03-threat-landscape.md)（第 3 章）
- [发布决策模型](#发布决策模型)

```mermaid
flowchart LR
    A["1 Initiate Change"] --> B["2 Load Artifacts"]
    B --> C["3 Security and Quality Review"]
    C --> D["4 Data / Artifact Decision"]
    D --> E["5 Train or Configure"]
    E --> F["6 Evaluate"]
    F --> G["7 Security Validation"]
    G --> H["8 Release Decision"]
    H --> I["9 Integrity and Provenance"]
    I --> J["10 Store and Monitor"]
```

![](../assets/diagrams/06-pipeline_01.png)
*图 - MLSecOps 生命周期控制模型：前置规划与威胁建模为从变更发起至存储与监控的十个控制点提供输入。*

## 生命周期控制点

| # | 控制点 | 安全目标 | 证据 / 输出 |
|---|---|---|---|
| 1 | `Initiate Change`（发起变更） | 可靠且经授权地启动发布、重训练、索引更新或托管服务配置变更 | 变更记录与范围 |
| 2 | `Load Artifacts`（加载产物） | 安全加载数据、基础模型与依赖项 | `Manifest`（清单）与哈希值 |
| 3 | `Security & Quality Review`（安全与质量评审） | 评审代码、数据、模型、依赖项、基础设施及托管服务配置 | 漏洞与质量报告 |
| 4 | `Data / Artifact Decision Point`（数据 / 产物决策点） | 若存在高风险，在训练/配置前予以阻断或升级处理 | `Go/No-Go`（通过/不通过）或例外决策 |
| 5 | `Train or Configure`（训练或配置） | 在可追溯的环境中进行训练、微调、RAG 索引更新或托管模型配置 | 训练后模型、配置记录或实验日志 |
| 6 | `Evaluate Model`（评估模型） | 性能、公平性与基线评估 | 评估报告 |
| 7 | `Security Validation`（安全验证） | 针对攻击、后门、提示词注入、RAG 泄漏以及智能体/工具滥用的验证 | 安全验证报告 |
| 8 | `Release Decision`（发布决策） | 最终的安全、业务与合规性评审 | 发布批准、拒绝或风险接受 |
| 9 | `Integrity and Provenance`（完整性与溯源） | 在适用时对模型/产物进行签名、保存托管服务配置快照以及记录溯源信息 | 签名、证明（Attestation）或配置证据 |
| 10 | `Store & Monitor`（存储与监控） | 安全存储并激活监控 | `Evidence Pack` 与遥测数据 |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）：生命周期可视化
- NIST AI RMF：跨生命周期的 Map / Measure / Manage

**实施指南（本指南）**
- [附录 E.6 - 主控制矩阵](17-appendix-e-implementation-reference.md#e6-主控制矩阵)

## 各控制点的实践说明

| 控制点 | 实践说明 |
|---|---|
| 1. `Initiate Change` | 变更应源自受信任的事件，例如已批准的合并请求、授权提交、定期评审、托管服务配置变更、RAG 数据源更新或人工审批。 |
| 2. `Load Artifacts` | 数据集、基础模型、Notebook 与依赖项必须从授权来源加载；`ModelScan`、pickle 检查以及包含哈希值的清单生成必须在训练前完成。 |
| 3. `Security & Quality Review` | 使用组织批准的工具评审密钥、依赖项、Notebook、容器、IaC、模型产物及托管服务配置。所列工具示例仅供参考；在您的环境中需先行验证其行为。 |
| 4. `Data / Artifact Decision Point` | 该决策点应阻断或升级处理未脱敏的敏感数据、严重漏洞、未授权数据源或投毒产物。 |
| 5. `Train or Configure` | 训练或配置变更必须以最小权限运行；参数、提示词、RAG 数据源版本及托管服务设置必须完整记录。 |
| 6. `Evaluate Model` | 除准确率外，还需检查 `F1`、公平性、初始鲁棒性及基线对齐等指标。 |
| 7. `Security Validation` | 经典模型、LLM/RAG 系统、智能体及启用 MCP 的系统需要不同的验证方法。应使用威胁模型中定义的版本化测试套件和验收标准。 |
| 8. `Release Decision` | 发布前必须评审安全策略、合规性要求与业务风险标准。 |
| 9. `Integrity and Provenance` | 应在可能的情况下对模型与受控产物进行签名；对于托管 AI 服务，则应记录经批准的服务/模型标识符、区域、API 版本、配置快照和访问策略。 |
| 10. `Store & Monitor` | 最终产物存入带有对象锁（Object Lock）的安全存储库；包含提示词、工具调用、响应及模型版本的遥测数据发送至 `SIEM/SOC`。 |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书：分阶段安全措施
- NIST SSDF：构建/加载阶段的产物评审与完整性主题

**实施指南（本指南）**
- [生命周期控制点](#生命周期控制点)
- [发布决策模型](#发布决策模型)
- [模型与产物控制](05-model-artifact-supply-chain.md)（第 5 章）

**运维与范围说明**
- *控制点表中引用的工具示例仅供参考；在将其用于门禁发布前，请在您的环境中验证扫描器与策略引擎的行为*

## 发布决策模型

> **核心规则（请先阅读）：**  
> - **发布决策（Release decisions）** = 控制点 **4、7、8**（策略 / Go/No-Go）。在 **Level 1**，4 和 8 需形成文档记录；**7 每次运行并记录结果**，但仅在 **Level 2+** 才成为**阻断性门禁**。  
> - **完整性检查点（Integrity checkpoint）** = 控制点 **9** — 独立于上述发布决策之外。当缺少签名、证明（Attestation）、验签或托管 API 配置证据时，它将**阻断存储/部署**。它**不是**同类型的第四个“策略发布决策”。  
> - 这些编号统一称为**控制点（CP）**。将 **Level（级别）** 保留用于成熟度（第 14 章）。切勿将“阶段（Stage）”作为第二套编号体系。

该模型区分了**产出证据的控制点**与**阻断性发布决策**。阻断性决策应当明确、形成文档并基于风险做出。若存在未脱敏的敏感数据、严重漏洞、安全验证未通过或策略评审未通过，除非记录了明确、有时限且经批准的例外，否则应中止发布。

| 类型 | 控制点 | 名称 | 角色 |
|---|---|---|---|
| **发布决策** | 4 | `Data / Artifact Decision Point` | 针对投毒数据、严重漏洞、未授权来源或未脱敏 PII 进行阻断或升级 |
| **安全验证决策** | 7 | `Security Validation` | 当对抗测试、红队测试、RAG 泄漏或智能体/工具验收标准未达标时阻断发布 |
| **最终发布决策** | 8 | `Release Decision` | 当合规、业务或运维策略未通过时阻断发布 |
| **完整性检查点** | 9 | `Integrity and Provenance` | 当缺少签名、证明、验证或托管服务配置证据时阻断存储/部署 |
| 产出证据的控制点 | 1–3, 5–6, 10 | 扫描/评审、训练/配置、评估、监控 | 产出证据；发现的问题可能影响控制点 4、7 或 8 的决策 |

**最低基线（Level 1）：** 控制点 **4 和 8** 的决策必须明确且形成文档；**控制点 7 安全验证在每次发布时运行**并记录结果。当定义了验收阈值后，控制点 7 在 Level 2+ 成为**阻断性决策**。控制点 **9** 的完整性/溯源证据在所有级别均属强制要求——若组织控制产物则使用签名，若调用托管 AI 服务则使用配置证据。

**完整生产基线（Level 2+）：** 除非存在正式且经审计的例外，否则决策点 **4、7 和 8** 在每次发布及 CT 周期中均为阻断性门禁；当缺少签名、证明、验证或托管服务配置证据时，控制点 **9** 的完整性/溯源检查点仍将**阻断存储/部署**。

### 将 CP 8 绑定至 CP 9（消除 TOCTOU 间隙）

CP 8 回答“此次变更是否可以发布？”而 CP 9 回答“**这个精确的产物**是否就是经批准的那个？”如果这两个回答使用的是不同的摘要（Digest），或者 CP 9 只是在集群已经拉取权重之后才填写的检查清单，攻击者就可能在审批与运行时之间调包模型（或 MCP 工具 Schema）——这就是典型的 **TOCTOU（检查时间与使用时间，time-of-check / time-of-use）** 间隙。

**必需模式（Level 2+）：**

1. 在 **CP 8**，将经批准的产物摘要（若涉及智能体，还包括固定的 MCP Schema 哈希值）记录在 Evidence Pack（`boundToCp9Digest`）中。
2. 在 **CP 9**，验证签名/证明，**并**验证提交给制品库或集群的摘要是否**等于** CP 8 绑定的摘要。
3. 在**准入路径（Admission Path）**（Kyverno/Gatekeeper/OPA、镜像验签或部署流水线 Conftest）中强制执行 CP 9，使未签名或摘要不匹配的工作负载永远无法被调度——参见[第 16 章准入控制](16-kubernetes-deployment-reference.md#准入控制验证已签名镜像)和示例策略 [`policies/cp8_cp9_admission`](../policies/zh/cp8_cp9_admission.md)。

CP 9 仍然是一个**完整性检查点**（而非第四个策略发布决策），但它必须作为**硬性的存储/部署门禁**，而非部署后的事后报告。

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001：变更与发布治理主题
- EU AI Act：技术文档与日志记录（高风险关联要求）

**实施指南（本指南）**
- [成熟度 Level 2 标准](14-maturity-roadmap.md#第-2-级运营级)（第 14 章）
- [机器可读 Evidence Pack](11-governance-evidence.md#机器可读的-evidence-pack)（第 11 章）
- [`policies/`](../policies/zh/README.md) — Conftest/OPA 示例

## 持续训练周期

部署之后，由于 `Data Drift`（数据漂移）、新数据产生或性能下降，模型可能需要重新训练。`Continuous Training`（持续训练，CT）周期绝不能走安全捷径。重训练的模型必须经历与初始模型相同的控制流程。

每个 `CT` 周期都必须重复控制点 4、7、8 的阻断性决策以及控制点 9 的完整性/溯源证据（参见[发布决策模型](#发布决策模型)）；控制点 1–3、5–6 和 10 仍需完整运行，并为这些决策提供依据。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Manage（AI 系统的监控与更新）
- ISO/IEC 42001：AI 系统的变更与持续改进

**实施指南（本指南）**
- [CT 周期中的控制点](#ct-周期中的控制点)
- [发布决策模型](#发布决策模型)
- [持续监控](10-monitoring-soc-ir.md)（第 10 章）

```mermaid
flowchart TB
    Monitor[Runtime Monitoring] --> Drift[Drift or New Data Detected]
    Drift --> Trigger[Trigger CT Review]
    Trigger --> Controls[Apply Lifecycle Control Points]
    Controls --> Canary[Canary or Shadow Deployment]
    Canary --> Decision{Metrics OK?}
    Decision -->|Yes| Promote[Promote Signed Model]
    Decision -->|No| Rollback[Rollback to Previous Signed Model]
```

![](../assets/diagrams/06-pipeline_02.png)
*图 - 持续训练（CT）周期在每次重训练时重新执行所需的生命周期控制点与决策点，不设任何安全捷径。*

## CT 周期风险

| 风险 | 推荐控制措施 |
|---|---|
| `Catastrophic Forgetting`（灾难性遗忘） | 在固定测试集上运行回归安全测试 |
| `Data Drift`（数据漂移） | 采用明确阈值的统计监控 |
| `Adversarial Drift`（对抗漂移） | 对可疑数据进行 SOC 分析与人工评审 |
| `Model Collapse`（模型坍塌） | 限制合成数据比例并监控输出多样性 |
| 过度频繁重训练 | 限制重训练频率，并在敏感场景中要求人工审批 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[持续验证](https://owaspai.org/go/continuousvalidation/)
- MITRE ATLAS：`AML.T0020` Poison Training Data（投毒训练数据）；漂移与重训练关联风险

**实施指南（本指南）**
- [数据漂移与对抗漂移的区别](#数据漂移与对抗漂移的区别)
- [三类安全测试](#三类安全测试)

## CT 周期中的控制点

| 步骤 | 控制点 | 状态 | 说明 |
|---|---|---|---|
| 1 | `Initiate Change` | 自动或人工触发 | 由漂移监控系统、新数据到达或已批准的变更请求触发 |
| 2 | `Load Artifacts` | 完整执行 | 加载新数据、基础模型与依赖项 |
| 3 | `Security & Quality Review` | 完整执行 | 扫描新数据、PII 检测与依赖项评审 |
| 4 | `Data / Artifact Decision Point` | 强制决策 | 训练/配置前的数据验证；未通过则中止或升级 |
| 5 | `Train or Configure` | 完整执行 | 在相同约束下基于新数据重训练或重新配置 |
| 6 | `Evaluate Model` | 完整执行 | 评估重训练模型的性能与公平性 |
| 7 | `Security Validation` | 强制安全决策（Level 2+ 阻断） | 对抗攻击、提示词注入、后门及 ASR 验收测试 |
| 8 | `Release Decision` | 强制发布决策 | 审批合规策略与验收标准 |
| 9 | `Integrity and Provenance` | 强制完整性检查点 | 在适用时进行数字签名、保存托管服务配置快照，并在晋级（Promote）前验证 |
| 10 | `Store & Monitor` | 完整执行 | 存储新版本并激活监控 |

CT 周期的基础控制措施包括：验证新数据的来源与质量、重新扫描产物与依赖项、执行必需的决策点、记录完整性/溯源信息，以及将结果记录在 `Evidence Pack` 中。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书：持续训练与监控阶段
- NIST AI RMF：Manage（部署后更新）

**实施指南（本指南）**
- [持续训练周期](#持续训练周期)
- [重训练模型的安全部署方法](#重训练模型的安全部署方法)
- [溯源与签名](05-model-artifact-supply-chain.md#溯源与签名)（第 5 章）

## 重训练模型的安全部署方法

| 方法 | 说明 |
|---|---|
| `Canary Deployment`（金丝雀部署） | 仅将 1% 至 5% 的真实流量路由至新模型；并将安全与性能指标同上一版本进行对比。 |
| `Shadow Mode`（影子模式） | 新模型与当前模型并行运行，但其响应不返回给用户；仅用于观察模型行为。 |
| `Automated Rollback`（自动回滚） | 若 `Prompt Injection` 发生率、策略错误率或性能下降超过阈值，系统自动回滚至上一个已签名模型。 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10（2025）：`LLM01` Prompt Injection（回滚触发条件）
- MITRE ATLAS：`AML.T0051` LLM Prompt Injection
- NIST AI RMF：Manage（AI 系统变更的部署与回滚）
- OpenSSF MLSecOps：模型更新的安全晋级模式

**实施指南（本指南）**
- [Kubernetes 部署参考 - 金丝雀与回滚](16-kubernetes-deployment-reference.md)（第 16 章）
- [监控与 SOC 集成](10-monitoring-soc-ir.md)（第 10 章）

**运维与范围说明**
- *金丝雀流量比例（1-5%）与回滚阈值均为示例；请结合 SLO 与事件响应剧本（Playbook）进行校准*

## 数据漂移与对抗漂移的区别

`Data Drift`（数据漂移）通常表现为特征分布变化、`Embedding Drift`（嵌入漂移）或 Schema 变更。相比之下，`Adversarial Drift`（对抗漂移）往往伴随着可疑提示词激增、异常工具调用或可疑会话模式。这两种现象必须配备各自独立的响应剧本。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[持续验证](https://owaspai.org/go/continuousvalidation/)
- MITRE ATLAS：`AML.T0051` LLM Prompt Injection
- `AML.T0053` AI Agent Tool Invocation（异常工具调用漂移）

**实施指南（本指南）**
- [CT 周期风险](#ct-周期风险)
- [三类安全测试](#三类安全测试)
- [SOC 检测与响应](10-monitoring-soc-ir.md)（第 10 章）

## 与 MLOps 生命周期及 OpenSSF 的对齐

> **与 OpenSSF 的关系：** [OpenSSF Secure MLOps 白皮书（2025 年 8 月）](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf)定义了一套涵盖九个阶段的可视化生命周期及安全措施。**本指南并非 OpenSSF 官方出版物。** 它是与之互补的社区参考文档，将类似的生命周期阶段映射至**明确的发布决策点（4、7、8）**、完整性/溯源证据（9）以及一份 `Evidence Pack`。完整的 OpenSSF 阶段到控制点映射参见[第 11 章](11-governance-evidence.md)。

| 标准 `MLOps` 阶段 | 本指南中的对应控制点 |
|---|---|
| `Planning and Design`（规划与设计） | 威胁建模与范围界定 |
| `Data Engineering`（数据工程） | 产物加载与控制点 4 决策 |
| `Experimentation`（实验） | 训练或配置与实验记录 |
| `ML Pipeline Dev & Test`（ML 流水线开发与测试） | 安全与质量评审及安全验证 |
| `CI` | 变更记录与初始决策证据 |
| `CD` | **CP8** 最终审批，**随后 CP9** 完整性/溯源证据，再进行发布准备 |
| `Continuous Training`（持续训练） | 监控触发后的重训练 |
| `Model Serving`（模型服务） | 运行时与推理基础设施 |
| `Continuous Monitoring`（持续监控） | 实时监控与 SOC 集成 |

### 参考资料 / 来源映射

**框架与标准**
- [OpenSSF Secure MLOps 白皮书（2025 年 8 月）](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf)：九阶段生命周期基线

**实施指南（本指南）**
- [OpenSSF 阶段映射](11-governance-evidence.md)（第 11 章）
- [生命周期控制点](#生命周期控制点)
- [发布决策模型](#发布决策模型)

## 常见实施挑战

| 挑战 | 实践建议 |
|---|---|
| `DevSecOps` 与 `MLSecOps` 威胁性质不同 | 为数据、模型和推理分别定义专属的威胁模型。 |
| 持续重训练的复杂性 | 在每个 CT 周期中强制执行决策点 **4、7、8** 与控制点 **9** 的完整性/溯源证据，并采用金丝雀部署。 |
| 模型内部行为不透明 | 将鲁棒性测试、运行时监控以及针对高风险场景的人工评审结合起来。 |
| 频繁重训练的风险 | 限制 CT 触发频率，并维持固定的安全基线用于对比。 |
| 输出真实性与可复现性 | 整合使用 `AI-BOM`、血缘追踪（Lineage）与签名机制。 |
| 风险评估困难 | 将运营风险与技术威胁分离，并持续生成 `Evidence Pack`。 |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：组织成熟度与风险处置
- ISO/IEC 42001：持续改进与资源规划

**实施指南（本指南）**
- [成熟度路线图](14-maturity-roadmap.md)（第 14 章）
- [最低安全基线](#最低安全基线)
- [反模式](09-anti-patterns.md)（第 9 章）

## 最低安全基线

| 领域 | 最低控制要求 |
|---|---|
| 供应链 | 使用 `ModelScan` 进行模型扫描并生成基础 `SBOM/AI-BOM` |
| 完整性 | CP **9**：在存储/部署前对受控产物进行签名/验签，**或**保存托管 API 配置快照 |
| 数据 | `Schema Validation`（模式校验）与 `PII Detection & Masking`（PII 检测与脱敏） |
| 生命周期决策 | Level 1：记录 **CP 4 和 8** 的决策；每次发布执行 **CP 7** 测试（记录结果；在 Level 2+ 启用阻断）；**CP 9** 完整性证据强制要求 |
| 经典模型 | 在安全验证阶段执行 `ART` 测试并设定数值化的 `ASR` 标准 |
| `LLM/RAG` | 自动化 `Prompt Injection` 测试与护栏（Guardrail）评估 |
| 运行时 | 部署在 `Inference Gateway`（推理网关）之后 |
| 监控 | 将工具调用、模型版本以及（在合法前提下）提示词/响应遥测数据发送至 `SIEM/SOC`——同时落实最小化原则、保留期限限制、访问控制及合规/法务审查（[第 4 章](04-data-security-privacy.md#提示词与遥测日志记录-vs-隐私gdpr-ccpa)；[第 10 章](10-monitoring-soc-ir.md#遥测所需数据)） |
| 事件响应 | 自动回滚与稳定版本快照 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP ML Top 10（草案）与 OWASP LLM Top 10（2025）：按领域划分的最低控制主题（`LLM01` 提示词注入）
- MITRE ATLAS：`AML.T0015` Evade AI Model（经典模型）
- `AML.T0051` LLM Prompt Injection
- `AML.T0053` AI Agent Tool Invocation（智能体/工具监控）
- OpenSSF MLSecOps：全生命周期基线安全措施

**实施指南（本指南）**
- [生命周期控制优先级排序](#生命周期控制优先级排序)
- [成熟度 Level 1](14-maturity-roadmap.md#第-1-级基础级)（第 14 章）
- [工具映射](12-threat-control-tools-map.md)（第 12 章）

**运维与范围说明**
- *所列工具（`ModelScan`、`ART`、`Garak`）仅为起点；可替换为能够产出同等证据的组织批准等效工具*

## 生命周期控制优先级排序

| 级别 | 控制要求 |
|---|---|
| `MUST`（Level 1 最低要求） | 产物评审；记录 **CP 4 和 8** 的决策；记录 **CP 7** 安全测试结果；强制要求 **CP 9** 完整性证据 |
| `MUST`（Level 2 生产要求） | 在每次发布和 CT 周期中执行 **CP 4、7、8** 的阻断性决策 + **CP 9** 完整性检查点 |
| `SHOULD` | 自动化生成 `SBOM/AI-BOM`、CT 中的金丝雀部署、自动化记录 `Evidence Pack` |
| `ADVANCED` | 全自动 CT 流程、高级回归安全测试以及将事件映射至 `MITRE ATLAS` |

### 参考资料 / 来源映射

**框架与标准**
- ISO/IEC 42001：AI 管理体系内按优先级排序的控制措施
- NIST AI RMF：分层实施与治理

**实施指南（本指南）**
- [成熟度路线图](14-maturity-roadmap.md)（第 14 章）
- [发布决策模型](#发布决策模型)
- [最低安全基线](#最低安全基线)

## 控制点 7 测试验收条件

验收阈值必须在组织的威胁模型中定义并进行版本管理；下表中的数值仅为示例，并非适用于所有系统的固定指标：

| 系统类型 | 测试套件 | 验收条件 |
|---|---|---|
| 经典模型 | `ART` 与后门评估 | `ASR` 与准确率下降幅度必须控制在威胁模型定义的阈值范围内。 |
| `LLM/RAG` | `Prompt Injection` 与检索泄漏探测 | 绕过率（Bypass Rate）小于或等于威胁模型阈值。 |
| 智能体 | 工具滥用与输出注入用例 | 固定回归测试集中不允许出现任何严重失败（Critical Fail）。 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 安全测试概览](https://owaspai.org/go/testing/)
- MITRE ATLAS：`AML.T0015` Evade AI Model
- `AML.T0051` LLM Prompt Injection
- `AML.T0053` AI Agent Tool Invocation
- `AML.T0110` AI Agent Tool Poisoning（智能体回归测试）

**实施指南（本指南）**
- [三类安全测试](#三类安全测试)
- [安全验收标准](05-model-artifact-supply-chain.md#安全验收标准)（第 5 章）
- [红队计划与安全测试节奏](#红队计划与安全测试节奏)

**运维与范围说明**
- *表中的阈值为示例；请在威胁模型和 Evidence Pack 中对验收标准进行版本化管理*

## 三类安全测试

切勿混淆以下几类测试——它们产出的证据不同，运行频率也不同：

| 类别 | 目的 | 执行时机 | 证据去向 |
|---|---|---|---|
| **常规安全测试** | 应用、基础设施、API 渗透测试（非 AI 专属） | 预生产 / 定期 | 标准 AppSec 报告；在控制点 3 中引用 |
| **持续验证（Continuous validation）** | 验证模型是否持续符合验收标准；通过回归测试检测漂移或投毒 | 每次发布、CT 周期及运行时监控 | 控制点 6 评估 + 控制点 10 遥测 |
| **AI 安全测试（红队）** | 模拟对抗攻击（规避、注入、窃取） | 控制点 7；执行频率见下文 | 存入 `Evidence Pack` 的安全验证报告 |

持续验证回答的是*“模型是否仍在按照我们批准的方式运行？”*，而 AI 安全测试回答的是*“攻击者能否突破我们的控制措施？”* 生产级 MLSecOps 对两者缺一不可；且两者均不能替代对宿主应用的常规渗透测试。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 安全测试概览](https://owaspai.org/go/testing/)
- [持续验证](https://owaspai.org/go/continuousvalidation/)
- MITRE ATLAS：`AML.T0015` Evade AI Model
- `AML.T0051` LLM Prompt Injection
- `AML.T0053` AI Agent Tool Invocation
- `AML.T0054` LLM Jailbreak

**实施指南（本指南）**
- [红队计划与安全测试节奏](#红队计划与安全测试节奏)
- [数据漂移与对抗漂移的区别](#数据漂移与对抗漂移的区别)
- [验证与确认（Verification vs. validation）](11-governance-evidence.md#验证verification与确认validation)（第 11 章）

## 红队计划与安全测试节奏

一次性的安全测试远远不够（第 9 章）。红队（Red Team）计划必须具备版本化管理、可重复性以及明确的测试节奏：

| 测试类型 | 工具示例 | 建议节奏 |
|---|---|---|
| 自动化提示词注入 / 越狱测试 | `Garak`、`Promptfoo`、`PyRIT` | 每次发布（每次构建运行**冒烟子集（Smoke Subset）**；在发布/CT 时运行完整套件——避免每次提交都调用生产 LLM API） |
| 经典模型对抗测试 | `ART`（FGSM、PGD、HopSkipJump——**仅限适用于视觉/表格数据的攻击**；参见第 12 章） | 每个新模型及每次 CT |
| 人工 / 基于场景的红队测试 | 内部或外部团队 | 每季度或重大发布前 |
| 安全回归测试 | 固定版本化测试套件 | 每次构建（自动化） |
| 智能体逻辑与工具滥用测试 | 自定义场景 | 每次智能体发布 |

每次运行的结果都必须连同测试套件哈希值一起记录在 `Evidence Pack` 中，以便进行基线对比（第 11 章）。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 安全测试概览](https://owaspai.org/go/testing/)
- MITRE ATLAS：`AML.T0015` Evade AI Model
- `AML.T0051` LLM Prompt Injection
- `AML.T0053` AI Agent Tool Invocation
- `AML.T0054` LLM Jailbreak

**实施指南（本指南）**
- [三类安全测试](#三类安全测试)
- [控制点 7 测试验收条件](#控制点-7-测试验收条件)
- [持续监控与测试节奏](10-monitoring-soc-ir.md)（第 10 章）

**运维与范围说明**
- *每次构建使用冒烟子集，将完整的 LLM API 测试套件保留到发布/CT 阶段运行，以控制成本与速率限制*

## 实施说明

本指南有意不提供可直接用于生产的 CI/CD 实现。在实际落地中，各项控制措施应当产出结构化、可评审的证据，以便人工审批者、策略引擎、MLOps 平台或发布工作流能够做出有据可查的决策。若缺少必需证据，除非记录了明确且经审计的例外，否则晋级流程应当中止。

第 12 章中的工具示例仅供参考，在将其用于发布决策前，必须先根据组织环境进行验证。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps：与实现无关的生命周期指导（非参考流水线）

**实施指南（本指南）**
- [工具映射与可执行示例](12-threat-control-tools-map.md)（第 12 章）
- [发布决策模型](#发布决策模型)
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）

**运维与范围说明**
- *当缺少必需证据时，除非记录了有时限且经审计的例外，否则晋级应当中止*

## 黄金法则

任何模型、RAG 索引、智能体配置或托管 AI 服务配置，在未具备适当的完整性/溯源证据、适用的 `SBOM/AI-BOM`、形成文档的发布决策，以及一份 `Evidence Pack` 或等效审计证据包之前，都不得进入 `Production`（生产环境）。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps：将完整性、溯源与监控作为发布先决条件
- ISO/IEC 42001：投入运营使用前形成文档的审批

**实施指南（本指南）**
- [实践原则](05-model-artifact-supply-chain.md#实践原则)（第 5 章）
- [什么是 Evidence Pack？](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [发布决策模型](#发布决策模型)

## 实战示例：一次发布穿越十个控制点

以下以**内部 RAG 支持助手**（托管 LLM API + 私有知识库）的完整发布过程为例，展示十个控制点以及 4 / 7 / 8 + 9 决策如何汇总为一份 Evidence Pack。本例仅作示范，并非强制规范。

| # | 控制点 | 本次发布中发生的操作 | 产出的证据 |
|---|---|---|---|
| 1 | Initiate Change（发起变更） | 工单：向知识库添加新的人力资源政策数据源 | 变更记录、请求人、预期用途 |
| 2 | Load Artifacts（加载产物） | 拉取托管模型引用与新的文档集 | 模型/部署 ID + 区域 + API 版本；数据源清单 |
| 3 | Security & Quality Review（安全与质量评审） | 扫描新文档中的密钥/PII；验证数据摄取（Ingestion）配置 | 扫描报告、配置快照 |
| **4** | **Data/Artifact Decision（阻断性）** | 在两个文件中发现 PII -> 在继续前进行隔离并重新脱敏 | **Go/No-Go 记录**、隔离日志 |
| 5 | Configure（配置） | 对清理后的文档进行分块、嵌入并构建索引至租户隔离索引 | 索引版本哈希、嵌入配置 |
| 6 | Evaluate（评估） | 在固定问题集上执行检索质量与事实依据（Grounding）检查 | 评估报告 |
| **7** | **Security Validation（L2+ 阻断性）** | 运行提示词注入与检索投毒红队冒烟测试套件 | **红队报告**、通过/失败结果 |
| **8** | **Release Decision（阻断性）** | 负责人评审证据；批准发布并附带记录在案的残余风险说明 | **发布批准**、残余风险说明 |
| 9 | Integrity & Provenance（完整性与溯源） | 对索引清单与 Evidence Pack 进行签名；记录部署配置 | 签名 + 验证日志、配置哈希 |
| 10 | Store & Monitor（存储与监控） | 通过金丝雀部署上线；向 SOC 开启检索与护栏遥测 | 遥测基线、金丝雀结果 |

**生成的 Evidence Pack（最低集合）：** 变更记录 - 数据源清单 - 扫描报告 - 控制点 4 决策 - 索引版本哈希 - 评估报告 - 控制点 7 红队报告 - 控制点 8 批准 + 残余风险说明 - 签名/验证日志 - 部署配置快照。在下一个持续训练 / 重建索引周期中，控制点 **4、7、8** 及控制点 **9** 的完整性证据将被完整重复——不设任何捷径。

## 运维总结

1. 没有形成文档的发布决策和完整性/溯源证据，绝不允许部署。
2. 训练流程启动前必须对模型文件进行全面扫描。
3. `CT` 周期必须不打折扣地重复必需的生命周期控制点。
4. 重训练模型必须通过金丝雀路径进入真实环境。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：生命周期总结——治理、映射、测量、管理与监控
- OpenSSF MLSecOps 白皮书：端到端安全 MLOps 检查清单主题

**实施指南（本指南）**
- [发布决策模型](#发布决策模型)
- [持续训练周期](#持续训练周期)
- [最低安全基线](#最低安全基线)
- [黄金法则](#黄金法则)
