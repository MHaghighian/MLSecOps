# 第 9 章：MLSecOps 中的反模式

## 为什么反模式很重要

AI 系统中的许多安全故障并非源于缺乏高级工具，而是源于错误的架构决策、对模型的过度信任、移除简单控制措施以及缺乏可审计的证据。本章总结了最常见的错误模式。

### 参考 / 来源映射

**框架与标准**
- NIST AI RMF：Govern / Map（架构与控制决策）
- OWASP AI Exchange：[风险分析](https://owaspai.org/go/riskanalysis/) - 控制措施缺失带来的残余风险

**实施指南（本指南）**
- [常见反模式](#常见反模式)
- [实用原则](#实用原则)

## 常见反模式

> 权威影子 AI（Shadow AI）指南：[第 11 章](11-governance-evidence.md#影子-ai-治理)。请保持下方表格中的影子 AI 行与其同步。

| 反模式 | 后果 | 正确替代方案 |
|---|---|---|
| 未使用 `Gateway` 直接运行模型 | 无输入、输出或遥测控制 | 使用 `AI Gateway` |
| 仅依赖检测的提示词注入防御（对工具调用型智能体仅使用过滤器/护栏，而缺乏设计层面隔离） | 即使分类器显示“绿色（通过）”，注入攻击仍会重定向工具或窃取数据 | L0 过滤器**加上** L1–L3 设计层面防御 — [第 7 章](07-llm-rag-security.md#提示词注入防御从过滤器到架构)；[Intent Gate](08-agentic-ai-security.md#intent-gate) |
| 完全信任模型输出 | 执行错误或不安全的决策 | 输出验证与人工审核 |
| 在测试中使用真实数据 | 数据泄露与隐私违规 | 脱敏数据或受控合成数据 |
| 模型无签名 | 存在被替换或篡改的可能 | `Model Signing`（模型签名）与证明（attestation） |
| 无 ACL 的 RAG | 内部文档泄露 | 检索时执行授权检查 |
| 拥有过多工具的智能体（Agent） | 工具滥用与权限提升 | `Scoped Tool Access`（受限工具访问）以及 [第 8 章“应做与禁止事项”](08-agentic-ai-security.md#智能体安全最佳实践与禁忌dos-and-donts) |
| 无 `Evidence Pack`（证据包） | 无法进行审计或事件分析 | 自动记录证据 |
| 仅扫描 SBOM 而不做发布决策 | 缺乏针对严重漏洞的阻断门禁 | 在控制点 4 处理依赖漏洞；在控制点 8 检查 SBOM/AI-BOM 完整性 |
| 在个人 ChatGPT/Copilot 中使用生产数据 | 影子 AI（Shadow AI）数据渗漏；未经批准的工具会绕过生命周期控制，从而带来虚假的安全感 | 企业级 AI 网关 + AI-AUP — [第 11 章](11-governance-evidence.md#影子-ai-治理) |
| IDE 中未受治理的 MCP | 工具投毒、影子 MCP（`MCP09`）、跑路式篡改（rug-pull） | MCP 白名单、网关、MCP **服务端静态扫描** + 已安装配置扫描 — [第 7 章](07-llm-rag-security.md#模型上下文协议mcp安全) |
| 将已签名模型部署在开放的 K8s 命名空间中 | 横向移动、未签名边车（sidecar）、GPU 滥用 | RBAC、NetworkPolicy、Kyverno — [第 16 章](16-kubernetes-deployment-reference.md) |
| 多租户共享 `Vector DB`（向量数据库） | 客户之间发生信息泄露 | 独立物理索引或严格隔离 |
| 智能体直连 `Production DB`（生产数据库） | 未经授权的数据篡改或导出 | 受限工具、只读视图与 `Intent Gate` |
| 未经安全验证的 `Auto-Retrain`（自动重训） | 将受投毒或性能退化的模型发布到生产环境 | 包含控制决策点 4、7、8 的完整 CT 周期 — [第 6 章](06-pipeline.md) |
| 未使用 `Sandbox`（沙箱）运行工具 | `RCE`（远程代码执行）或 API 滥用 | 独立容器、受限出站流量及白名单 |
| 未经扫描使用 `Pickle` | 反序列化攻击与恶意代码执行 | `ModelScan` 扫描并禁用不安全格式 |
| 无提示词/响应日志记录 | 无法分析安全事件 | 运行时遥测与受控保留策略 |
| 用工具替代控制措施 | 虚假的安全感 | 威胁建模、策略与证据 |

### 参考 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 5 章、`6.7`、`6.9`、`6.11.4` 以及第 7 章（跨生命周期的安全保障连续性）
- MITRE ATLAS：`AML.T0053` AI 智能体工具调用、`AML.T0080` AI 智能体上下文投毒、`AML.T0110` AI 智能体工具投毒
- OWASP LLM Top 10 (2025)：`LLM01`-`LLM10`，OWASP Agentic（`ASI02`），OWASP MCP Top 10（`MCP03`、`MCP09`）

**实施指南（本指南）**
- 上表中的交叉引用对应第 2、4–8、11、16 章

## 无溯源信息的模型

最危险的状态之一，是团队不清楚构建模型具体使用了哪些数据、代码、依赖项和参数。在这种情况下，即使模型运行良好，从安全角度来看也是不可辩护的（不可信且无法追责）。

征兆：

- 模型已入库（Registry），但数据来源不明。
- 未记录训练代码版本。
- 不存在安全测试结果。
- 未存储模型哈希值和签名。

### 参考 / 来源映射

**框架与标准**
- OWASP ML Top 10（草案）：`ML06` 供应链、`ML10` 模型投毒
- OpenSSF MLSecOps 白皮书（2025）：制品溯源与签名
- MITRE ATLAS：`AML.T0058` 发布投毒模型
- `AML.T0020` 污染训练数据

**实施指南（本指南）**
- [模型签名与溯源](05-model-artifact-supply-chain.md#溯源与签名)（第 5 章）
- [生命周期控制点 2、8、9](06-pipeline.md#生命周期控制点)（第 6 章）

## 无安全边界的 RAG

在一些架构中，组织内的所有文档都会进入 `Vector DB`，模型在响应时可自由使用这些内容。这会使对话系统沦为数据泄露通道。

正确的控制措施：

- 为摄取（ingest）来源设置 `Allowlist`（白名单）
- 查询时的访问控制
- 租户隔离
- 移除敏感或未授权文档
- `Retrieval Leakage`（检索泄露）测试

### 参考 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM02` 敏感信息泄露
- MITRE ATLAS：`AML.T0070` RAG 投毒
- `AML.T0066` 检索内容构造

**实施指南（本指南）**
- [RAG 安全](07-llm-rag-security.md)（第 7 章）
- [数据访问控制](04-data-security-privacy.md)（第 4 章）

## 无工具控制的智能体（Agent）

一个拥有大量敏感工具访问权限的智能体，在遭遇 `Prompt Injection`（提示词注入）或规划错误时，可能会从助手转变为内部攻击者。[第 8 章中的智能体“应做与禁止事项”检查清单](08-agentic-ai-security.md#智能体安全最佳实践与禁忌dos-and-donts)以及[六大攻击域](08-agentic-ai-security.md#六个攻击域)为该反模式提供了正向控制模型。

```mermaid
flowchart LR
    PromptInjection[Prompt Injection] --> Agent[Over-privileged Agent]
    Agent --> Tool[Dangerous Tool]
    Tool --> Impact[Data Leak or Destructive Action]
```

![](../assets/diagrams/09-anti-patterns_01.png)

*图 - 拥有大量敏感工具的智能体如何在提示词注入下从助手转变为内部攻击者，以及遏制该风险的受限工具控制模型。*

### 参考 / 来源映射

**框架与标准**
- OWASP Agentic：`ASI02` 工具滥用
- OWASP LLM Top 10 (2025)：`LLM01` 提示词注入
- `LLM06` 过度授权（Excessive Agency）
- MITRE ATLAS：`AML.T0053` AI 智能体工具调用
- `AML.T0051` LLM 提示词注入
- `AML.T0110` AI 智能体工具投毒

**实施指南（本指南）**
- [智能体应做与禁止事项](08-agentic-ai-security.md#智能体安全最佳实践与禁忌dos-and-donts)（第 8 章）
- [六大攻击域](08-agentic-ai-security.md#六个攻击域)（第 8 章）

## 一次性安全测试

模型及其运行环境处于不断变化之中。如果仅在首次发布时运行安全测试，那么重训、数据变更、提示词变更、工具变更或基础模型变更都可能使先前的控制措施失效。

正确模式：

- 每次构建均执行安全测试
- 针对攻击场景的回归测试
- 已签名的基线
- `Runtime`（运行时）监控

### 参考 / 来源映射

**框架与标准**
- OWASP AI Exchange：[持续验证](https://owaspai.org/go/continuousvalidation/)
- NIST AI RMF：Measure / Manage（持续保障）
- ISO/IEC 42001：变更与监控主题

**实施指南（本指南）**
- [红队计划与安全测试节奏](06-pipeline.md#红队计划与安全测试节奏)（第 6 章）
- [监控](10-monitoring-soc-ir.md)（第 10 章）

## 实用原则

只要系统基于隐式信任运行，就很可能存在 `Anti-pattern`（反模式）。在 `MLSecOps` 中，必须用控制、证据与限制来取代信任。

### 参考 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：相关模式映射至 `LLM01`-`LLM10` 主题

**实施指南（本指南）**
- [成熟度路线图 - 常见错误](14-maturity-roadmap.md#成熟度演进路径上的常见错误)（第 14 章）
