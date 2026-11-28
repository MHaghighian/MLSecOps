# 第 13 章：案例研究与经验教训

## 本章目标

案例研究表明，`MLSecOps` 风险并非纸上谈兵。许多安全事件源于数据、模型、供应链、访问控制与运行时环境的叠加组合。

> **来源说明：** 每个案例的原始参考文献均内联列于下文，并汇总于[声明与证据（Claims & Evidence）](15-conclusion-appendix.md#附录论断与证据)附录（第 15 章）。

**图例：** **已记录事件（Documented incident）** = 已公开 `CVE`、厂商研究报告或附有原始来源的广泛引用报告。**示例模式（Illustrative pattern）** = 用于威胁建模的设计反模式，而非单一厂商 `CVE`。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS 案例研究：https://atlas.mitre.org/
- AI 事件数据库（AI Incident Database）：https://incidentdatabase.ai/ （OWASP AI Exchange：https://owaspai.org/ ）

**实施指南（本指南）**
- [声明与证据附录（Claims & Evidence）](15-conclusion-appendix.md#附录论断与证据)（第 15 章）
- [威胁-控制映射](12-threat-control-tools-map.md)（第 12 章）

## LeftoverLocals（CVE-2023-4969）— **已记录事件**

`Trail of Bits` 于 2024 年 1 月报告了 `LeftoverLocals` 漏洞：GPU 内存中残留的 LLM 响应数据可被跨进程读取，导致跨应用数据泄露（涉及 Apple、Qualcomm、AMD 与 Imagination GPU）。

**参考来源：** [Trail of Bits — LeftoverLocals (2024)](https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/)；[CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969)

经验教训：

- 更新 GPU 驱动程序
- 推理结束后执行内存清理（Memory sanitization）
- 在多租户 GPU 环境中实施进程隔离

### 参考资料 / 来源映射

**框架与标准**
- [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969)；Trail of Bits - [LeftoverLocals (2024)](https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/)

**实施指南（本指南）**
- [GPU 隔离](16-kubernetes-deployment-reference.md#gpu-隔离与共享推理)（第 16 章）
- [声明与证据 - LeftoverLocals](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## MLflow 与 MLOps 平台漏洞 — **已记录事件**

多个 `CVE` 曾影响 `MLflow`（例如历史版本中的路径遍历和身份验证薄弱环节）。未经加固的模型注册表（Registry）与实验追踪（Experiment tracking）系统若未打补丁，可能暴露云凭证与制品。

**参考来源：** [NVD — MLflow CVE 列表](https://nvd.nist.gov/vuln/search/results?query=mlflow)；[MLflow 安全公告](https://github.com/mlflow/mlflow/security/advisories)

经验教训：

- 定期为 MLOps 平台修补漏洞
- 启用身份验证与网络分段
- 切勿在未配置身份验证的情况下将 MLflow 暴露到公网

### 参考资料 / 来源映射

**框架与标准**
- [NVD - MLflow CVE 列表](https://nvd.nist.gov/vuln/search/results?query=mlflow)
- [MLflow 安全公告](https://github.com/mlflow/mlflow/security/advisories)

**实施指南（本指南）**
- [MLOps 基础设施漏洞](05-model-artifact-supply-chain.md#mlops-基础设施漏洞)（第 5 章）

## ClearML 与 Confused Learning — **已记录事件**

`HiddenLayer` 针对 `ClearML` 平台的研究表明，攻陷代理节点（Agent）或篡改元数据的攻击者可以投毒整条训练流水线（该攻击被称为 `Confused Learning`）。

**参考来源：** HiddenLayer（*NOT SO CLEAR: How MLOps Solutions Can Muddy the Waters of Your Supply Chain*），见 [HiddenLayer Innovation Hub](https://www.hiddenlayer.com/innovation-hub)；安全公告：[CVE-2024-24590](https://nvd.nist.gov/vuln/detail/CVE-2024-24590)、[CVE-2024-24591](https://nvd.nist.gov/vuln/detail/CVE-2024-24591)

经验教训：

- 加固 MLOps 代理节点（Agent）
- 对制品使用白名单（Allowlist）
- 将不同训练环境彼此隔离

### 参考资料 / 来源映射

**框架与标准**
- HiddenLayer（*NOT SO CLEAR*, 2024）— [Innovation Hub](https://www.hiddenlayer.com/innovation-hub)；[CVE-2024-24590](https://nvd.nist.gov/vuln/detail/CVE-2024-24590)、[CVE-2024-24591](https://nvd.nist.gov/vuln/detail/CVE-2024-24591)

**实施指南（本指南）**
- [全生命周期投毒分类体系](05-model-artifact-supply-chain.md#全生命周期投毒分类体系)（第 5 章）
- [声明与证据 - SILENT SABOTAGE / ClearML](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## SILENT SABOTAGE（HuggingFace 转换机器人）— **已记录事件**

在一次真实的供应链攻击中，攻击者滥用了 HuggingFace 上一个负责将 `pickle` 模型转换为 `safetensors` 的公共机器人，将恶意代码植入看似安全的制品中。

**参考来源：** [HiddenLayer — SILENT SABOTAGE](https://hiddenlayer.com/research/silent-sabotage/)

经验教训：

- 仅仅将格式转换为 `safetensors` 并不保证安全。
- 转换工具与机器人本身就是攻击面。
- 即使对安全格式也必须执行制品扫描。

### 参考资料 / 来源映射

**框架与标准**
- HiddenLayer - [SILENT SABOTAGE](https://hiddenlayer.com/research/silent-sabotage/)

**实施指南（本指南）**
- [AI 供应链](05-model-artifact-supply-chain.md#ai-供应链)（第 5 章）
- [声明与证据 - SILENT SABOTAGE / ClearML](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## BentoML 与 LangChain 反序列化 RCE — **已记录事件**

`BentoML` 和 `LangChain` 中的历史 `CVE` 允许不安全的反序列化路径，当加载恶意制品时会导致推理或工具主机发生远程代码执行（`RCE`）。

**参考来源：** [CVE-2025-27520（BentoML 反序列化 RCE）](https://nvd.nist.gov/vuln/detail/CVE-2025-27520)；[CVE-2025-68664（LangChain 核心序列化注入）](https://nvd.nist.gov/vuln/detail/CVE-2025-68664)；[LangChain 安全公告](https://github.com/langchain-ai/langchain/security/advisories)

经验教训：

- 禁用不安全的反序列化
- 为模型服务（Model serving）启用沙箱隔离
- 在发布 CVE 后立即更新

### 参考资料 / 来源映射

**框架与标准**
- [CVE-2025-27520（BentoML 反序列化 RCE）](https://nvd.nist.gov/vuln/detail/CVE-2025-27520)
- [CVE-2025-68664（LangChain 核心序列化注入）](https://nvd.nist.gov/vuln/detail/CVE-2025-68664)
- [LangChain 安全公告](https://github.com/langchain-ai/langchain/security/advisories)

**实施指南（本指南）**
- [不安全格式的风险](05-model-artifact-supply-chain.md#不安全格式的风险)（第 5 章）
- [声明与证据 - BentoML / LangChain 反序列化 RCE](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## HuggingFace：大规模不安全模型 — **已记录事件**

`ModelScan` 与 ReversingLabs 的研究（2025 年 2 月）在 HuggingFace 上识别出超过 3,300 个不安全模型——主要为基于 pickle 的 `RCE`。

**参考来源：** [ReversingLabs — Unsafe ML models on Hugging Face (2025)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)

经验教训：

- 加载前执行强制扫描
- 优先使用 `safetensors` 而非 pickle
- 建立模型来源白名单（Allowlist）

### 参考资料 / 来源映射

**框架与标准**
- ReversingLabs - [Unsafe ML models on Hugging Face (2025)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)

**实施指南（本指南）**
- [模型安全控制](05-model-artifact-supply-chain.md#模型安全控制)（第 5 章）
- [声明与证据 - HuggingFace 不安全模型](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## 智能体 API 密钥暴露模式 — **示例模式**

在智能体（Agent）架构中，将提供商 API 密钥保存在提示词、工具配置或智能体记忆（Memory）中会形成现实的暴露路径：实现提示词注入（Prompt injection）或工具输出操纵的攻击者可能诱使智能体从上下文中泄露凭证。这属于**应避免的设计模式**，而非单一已记录的厂商事件。

经验教训：

- 为 API 密钥使用代理网关（智能体绝不应直接看到真实密钥）
- 发生安全事件后立即轮换密钥
- 将凭证与模型上下文隔离

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM02`（敏感数据泄露）
- OWASP Agentic：`ASI02`（工具滥用导致凭证暴露路径）

**实施指南（本指南）**
- [意图门控（Intent Gate）](08-agentic-ai-security.md#intent-gate)（第 8 章）
- [密钥与机密管理](05-model-artifact-supply-chain.md#密钥与机密管理)（第 5 章）

**运维与范围说明**
- *智能体 API 密钥暴露是一种示例性的设计反模式，而非单一厂商 CVE*

## 模型仓库中基于 Pickle 的 RCE — **已记录事件（模式类别）**

以 `pickle` 等不安全格式发布的模型在加载时可能执行任意代码。相关研究与扫描行动（参见上文 HuggingFace 案例及第 5 章）记录了此类风险的广泛存在。

经验教训：

- 模型加载必须在沙箱中执行。
- 必须限制或禁止不安全格式。
- 必须在加载前运行 `ModelScan` 与制品控制检查。

### 参考资料 / 来源映射

**框架与标准**
- ReversingLabs - [Unsafe ML models on Hugging Face (2025)](https://www.reversinglabs.com/blog/unsafe-machine-learning-models-on-hugging-face)
- MITRE ATLAS：`AML.T0058`（发布投毒模型）

**实施指南（本指南）**
- [不安全格式的风险](05-model-artifact-supply-chain.md#不安全格式的风险)（第 5 章）
- [HuggingFace 不安全模型案例](#huggingface大规模不安全模型-已记录事件)（本章）

## PoisonGPT 与 AI 供应链 — **已记录事件（研究演示）**

在 `PoisonGPT` 演示（Mithril Security，2023）中，研究人员有意向 Hugging Face 上传了一个被投毒的 GPT-2 模型，以证明公共仓库可能分发带有后门的模型——该模型表面看似合法，却会生成受攻击者控制的输出。其核心风险在于公共模型中心（Model hub）的供应链信任问题，而不仅仅是名称拼写仿冒（Typosquatting）。

**参考来源：** Mithril Security — *PoisonGPT* (2023)（[Mithril Security 博客](https://blog.mithrilsecurity.io/)、[GitHub](https://github.com/mithril-security)）

经验教训：

- 对模型来源使用白名单（Allowlist）
- 验证签名与溯源信息（Provenance）
- 记录基础模型哈希（Hash）
- 防范相似名称与拼写仿冒（补充控制；PoisonGPT 本身是有意上传的投毒模型，而非命名冲突）

### 参考资料 / 来源映射

**框架与标准**
- Mithril Security - *PoisonGPT* (2023)（[博客](https://blog.mithrilsecurity.io/)、[GitHub](https://github.com/mithril-security)）

**实施指南（本指南）**
- [溯源与签名](05-model-artifact-supply-chain.md#溯源与签名)（第 5 章）
- [声明与证据 - PoisonGPT](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## 公共系统中的提示词注入 — **已记录事件（类别）**

公开报告涵盖了针对面向客户 LLM 产品的聊天机器人护栏绕过、指令泄露和越狱（Jailbreak）事件（例如早期 Bing/Sydney 交互案例、ChatGPT 插件滥用模式）。此类问题很少对应单一特定 CVE，应将其视为需要持续红队测试（Red team）的运维威胁类别。

**参考来源：** OWASP LLM Top 10 `LLM01`；[AI Incident Database](https://incidentdatabase.ai/)（搜索：prompt injection）

经验教训：

- LLM 安全不能仅靠提示词解决。
- `Gateway`（网关）与 `Output Gate`（输出门控）至关重要。
- 必须持续开展红队测试。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM01`
- [AI Incident Database](https://incidentdatabase.ai/)（搜索：prompt injection）

**实施指南（本指南）**
- [直接与间接提示词注入](07-llm-rag-security.md#直接与间接提示词注入)（第 7 章）
- [红队测试计划](06-pipeline.md#红队计划与安全测试节奏)（第 6 章）

## 影子 LLM 使用与数据边界 — **已记录事件**

员工将源代码、日志或客户数据输入公共 LLM 工具，会导致数据流出组织边界。Samsung 于 2023 年公开报告在敏感代码被粘贴至服务后限制 ChatGPT 的使用；类似模式影响着众多企业。

**参考来源：** [Reuters — Samsung ChatGPT leak policy (2023)](https://www.reuters.com/technology/samsung-bans-use-generative-ai-tools-like-chatgpt-after-april-internal-data-leak-2023-05-02/)

经验教训：

- 必须制定明确的公共 LLM 使用政策。
- 严禁将生产数据输入公共服务。
- 必须启用组织级网关与输出 `DLP`。

### 参考资料 / 来源映射

**框架与标准**
- [Reuters - Samsung ChatGPT leak policy (2023)](https://www.reuters.com/technology/samsung-bans-use-generative-ai-tools-like-chatgpt-after-april-internal-data-leak-2023-05-02/)

**实施指南（本指南）**
- [影子 AI 治理（Shadow AI governance）](11-governance-evidence.md#影子-ai-治理)（第 11 章）
- [声明与证据 - 影子 AI](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## Copilot 与 RAG 中的间接提示词注入 — **已记录事件（研究）**

Greshake 等人（2023）演示了在集成 LLM 的应用中通过检索内容实施的间接注入（Indirect injection）；此后，针对 Microsoft Copilot 及同类工具通过检索媒介进行操纵的研究不断涌现。

**参考来源：** Greshake, K. 等人 (2023). "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"；[Microsoft Copilot 安全指南](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

经验教训：

- 必须默认外部来源不可信。
- 必须对检索输出进行净化（Sanitize）。
- 未经控制的内容不得进入模型上下文。

### 参考资料 / 来源映射

**框架与标准**
- Greshake, K. 等人 (2023). "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"
- [Microsoft Copilot 安全指南](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**实施指南（本指南）**
- [检索投毒（Retrieval Poisoning）](07-llm-rag-security.md#检索投毒)（第 7 章）
- [声明与证据 - 间接注入](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

## DevOps 内部的 AI 工具 — **示例模式**

将 AI 集成到开发工作流中（例如代码建议或针对代码仓库的对话）会将攻击面扩大至代码、机密信息与仓库权限。AI 辅助的 IDE 与 CI 集成需要独立于生产环境 LLM API 的威胁模型。

经验教训：

- 必须根据用户的实际权限限制模型对代码仓库的访问。
- 发送给模型的上下文不得包含机密或敏感数据。
- 机密扫描（Secret scanning）依然是 `DevSecOps` 与 `MLSecOps` 的强制性控制项。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM03`（供应链）
- OWASP ASI：`ASI02`（过度的工具/仓库访问权限）

**实施指南（本指南）**
- [常见反模式](09-anti-patterns.md#常见反模式)（第 9 章）
- [智能体参考架构](08-agentic-ai-security.md#智能体参考架构)（第 8 章）

**运维与范围说明**
- *AI 集成至 DevOps 的风险是用于威胁建模的示例模式，而非单一已发布的 CVE*

## 组织知识库中的 RAG — **示例模式**

当所有组织知识不加过滤地摄入 `Vector DB`（向量数据库）时，内部问答系统可能成为文档泄露的路径。如果在检索时未强制执行 `ACL`（访问控制列表），用户可能会收到基于其无权查看文档生成的回答。

经验教训：

- 必须在查询时（Query time）应用 ACL。
- 跨租户共享索引存在严重风险。
- 检索泄露测试必须纳入流水线。

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM04`（RAG 语料库投毒）
- MITRE ATLAS：`AML.T0070`（RAG 投毒）

**实施指南（本指南）**
- [RAG 中的三层控制](07-llm-rag-security.md#rag-三层控制)（第 7 章）
- [缺乏安全边界的 RAG](09-anti-patterns.md#无安全边界的-rag)（第 9 章）

**运维与范围说明**
- *组织 RAG 的 ACL 失效属于示例模式；请结合自身租户模型与数据分类进行映射*

## MCP 红队测试实验室 — **示例模式**

在生产环境部署 MCP 之前，使用 [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) 和 [mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) 对团队进行工具投毒（Tool poisoning）、撤地毯攻击（Rug pulls）与跨服务器遮蔽（Cross-server shadowing）培训。将实验练习与 **Snyk Agent Scan** 或 **mcps-audit** 结合使用，使参与者能够看到扫描器针对存在漏洞配置的输出结果。

使用 [SlowMist MCP 安全检查清单](https://github.com/slowmist/MCP-Security-Checklist) 作为自评估工作表来验证修复效果。

### 参考资料 / 来源映射

**框架与标准**
- [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server)
- [mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments)
- [SlowMist MCP 安全检查清单](https://github.com/slowmist/MCP-Security-Checklist)
- OWASP MCP Top 10：`MCP03`、`MCP09`

**实施指南（本指南）**
- [模型上下文协议（MCP）安全](07-llm-rag-security.md#模型上下文协议mcp安全)（第 7 章）
- [声明与证据 - MCP 安全实验室](15-conclusion-appendix.md#附录论断与证据)（第 15 章）

**运维与范围说明**
- *MCP 红队测试实验室是使用刻意构造的脆弱配置进行训练的模式——并非生产环境控制措施*

## 经验教训总结

| 失效模式 | 关键控制措施 |
|---|---|
| 来自公共仓库的投毒模型 | 签名、白名单、扫描 |
| 提示词注入 | 网关、护栏（Guardrail）、红队测试 |
| 向公共 LLM 泄露数据 | 安全策略、DLP、员工培训 |
| 缺乏 ACL 的 RAG | 检索阶段授权校验 |
| 拥有过度权限的智能体 | 限权工具访问与意图门控（Intent gate） |
| 未受治理的 MCP 服务器 | 白名单、网关、Agent Scan / mcps-audit |

### 参考资料 / 来源映射

**框架与标准**
- 上述各案例中引用的 CVE/NVD 条目
- 对应映射的 MITRE ATLAS 研究

**实施指南（本指南）**
- [反模式](09-anti-patterns.md)（第 9 章）

## 实践原则

在大多数安全事件中，失效并非仅仅来自模型本身。失效源于对数据、工具、供应链、上下文或用户的过度信任。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS 案例研究：https://atlas.mitre.org/

**实施指南（本指南）**
- [经验教训总结](#经验教训总结)（本章）
- [反模式](09-anti-patterns.md)（第 9 章）
