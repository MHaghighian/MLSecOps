# 第 5 章：模型、制品与供应链安全

## 作为安全资产的模型

模型不仅仅是训练过程输出的一个文件。模型是一种敏感资产，其中可能包含决策逻辑、训练数据、组织知识以及知识产权价值。因此，必须将其作为安全制品（`Artifact`）进行管理。

在 `MLSecOps` 中，每个模型都必须具有明确的来源、版本、哈希、签名、评估指标、安全测试结果以及发布授权。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 5 章（供应链）、第 `6.7` 条（直接模型投毒）、第 `6.11.4` 条（AI 溯源）、附录 B（供应链篡改）、附录 C（联邦/分布式机器学习）
- MITRE ATLAS 供应链与模型完整性技术
- 适用于制品溯源的 NIST SSDF / SLSA 主题
- OWASP ML Top 10（草案）

**实施指南（本指南）**
- [生命周期控制点 2、7、8、9](06-pipeline.md#生命周期控制点)（第 6 章）

## 模型安全控制

| 控制项 | 目的 |
|---|---|
| 模型制品扫描（`Model Artifact Scanning`） | 识别不安全文件（如 `pickle`）和恶意代码 |
| 后门检测（`Backdoor Detection`） | 检测条件触发或基于触发器（`Trigger-based`）的行为 |
| 对抗鲁棒性测试（`Adversarial Robustness Testing`） | 衡量模型对受操纵输入的抵抗能力 |
| 模型签名（`Model Signing`） | 确保真实性并防止模型被替换 |
| 溯源追踪（`Provenance Tracking`） | 记录模型从数据到发布的构建路径 |
| 访问控制（`Access Control`） | 限制模型的下载、加载和执行 |

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 `6.3` 条（逃逸攻击）、第 `6.7` 条（直接模型投毒）、第 `6.11.4` 条（溯源）、附录 B
- MITRE ATLAS：`AML.T0015` 逃逸 AI 模型（Evade AI Model）、`AML.T0058` 发布投毒模型（Publish Poisoned Models）
- OWASP ML Top 10（草案）与 OWASP AI Exchange：[模型投毒](https://owaspai.org/go/modelpoison/)、[供应链模型投毒](https://owaspai.org/go/supplymodelpoison/)（开放配套资料）

**实施指南（本指南）**
- [最低对抗鲁棒性要求](#最低对抗鲁棒性要求)
- [溯源与签名](#溯源与签名)
- [生命周期控制点 2、7、9](06-pipeline.md#生命周期控制点)（第 6 章）

## 最低对抗鲁棒性要求

本节对于表格（`Tabular`）、视觉（`Vision`）和语音（`Speech`）等经典模型尤为重要。在 `LLM` 系统中，安全评估通常使用 `Garak` 或 `Promptfoo` 等工具，重点关注提示词注入（`Prompt Injection`）、越狱（`Jailbreak`）和检索泄露（`Retrieval Leakage`）。

对抗鲁棒性测试（`Adversarial Robustness Testing`）的目标是确定攻击者是否能够通过微小且受控的输入变化引导模型做出错误决策。该测试必须纳入部署前安全验证（`Pre-Deployment Security Validation`）。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0015` 逃逸 AI 模型（Evade AI Model）
- `AML.T0051` LLM 提示词注入（LLM Prompt Injection，LLM/RAG 验证路径）
- OWASP LLM Top 10 (2025)：`LLM01` 提示词注入（Prompt Injection，LLM 系统）
- OWASP ML Top 10（草案）：对抗逃逸与鲁棒性主题
- NIST AI RMF：测量（Measure，模型性能与鲁棒性）

**实施指南（本指南）**
- [测试前定义威胁模型](#测试前定义威胁模型)
- [最低安全测试要求](#最低安全测试要求)
- [控制点 7 测试验收条件](06-pipeline.md#控制点-7-测试验收条件)（第 6 章）

## 测试前定义威胁模型

没有明确威胁模型的安全测试结果在运维上的价值有限。在运行对抗测试之前，至少必须回答以下问题：

| 问题 | 示例 | 主题 |
|---|---|---|
| 谁（`Who`） | 外部攻击者、内部用户、机器人或自动化服务 | 攻击者是谁？ |
| 何处（`Where`） | 推理 API、批量评分、应用程序或已连接的服务 | 攻击发生在哪里？ |
| 目标（`Goal`） | 逃逸（`Evasion`）、模型提取（`Model Extraction`）或服务中断 | 攻击者的目标是什么？ |
| 知识（`Knowledge`） | 黑盒（`Black-box`）或白盒（`White-box`） | 攻击者掌握多少知识？ |

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：映射（Map，上下文与风险界定）
- MITRE ATLAS：按攻击者知识与目标选择技术
- OWASP AI Exchange：[AI 安全测试概览](https://owaspai.org/go/testing/)

**实施指南（本指南）**
- [MLSecOps 风险分析工作流](02-scope-risk-threat-model.md#mlsecops-风险分析工作流)（第 2 章）
- [威胁态势](03-threat-landscape.md)（第 3 章）
- [模型窃取与提取路径](#模型窃取与提取路径)

## 最低安全测试要求

- 使用版本化的安全测试套件（`Security Test Suite`），确保每个模型版本的测试都可重复。
- 使用 `ART` 等工具运行对抗测试。
- 在视觉模型上使用 `FGSM` 和 `PGD` 等方法。
- 使用 `HopSkipJump` 等方法模拟黑盒场景。
- 检查后门（`Backdoor`）或隐藏触发器，尤其是在预训练模型或迁移学习模型中。
- 使用 `AVIBench` 或 `ART` 的多模态扩展等框架，针对对抗性视觉指令（`Adversarial Visual-Instructions`）和 OCR 注入对多模态模型（`Multimodal/VLM`）运行鲁棒性测试。
- 将结果与已签名的基线进行对比，而不仅仅是简单的通过/失败判断。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0015` 逃逸 AI 模型（Evade AI Model）
- `AML.T0058` 发布投毒模型（Publish Poisoned Models，后门评估）
- OWASP AI Exchange：[AI 安全测试概览](https://owaspai.org/go/testing/)

**实施指南（本指南）**
- [安全验收标准](#安全验收标准)
- [安全评估输出](#安全评估输出)
- [工具映射与 ART 示例](12-threat-control-tools-map.md)（第 12 章）

**运维与范围说明**
- *工具示例（`ART`、`AVIBench`、`FGSM`/`PGD`/`HopSkipJump`）仅作说明用途；请结合您的模态与威胁模型验证攻击测试套件*

## 不安全格式的风险

某些模型存储格式（如 `pickle`）在加载时可能导致代码执行。在此类情况下，仅仅打开一个投毒模型就可能使攻击者在训练或部署环境中执行任意代码。

推荐原则：

- 尽可能使用更安全的格式，例如 `safetensors`
- 在加载前扫描所有制品（`Artifact`）
- 在隔离环境中加载模型
- 禁止加载来自未知来源的模型

> 警告：“转换为安全格式”这一路径本身也可能成为攻击面。“SILENT SABOTAGE”研究表明，某公共平台上的 `pickle` 转 `safetensors` 转换机器人曾被滥用以生成投毒制品。因此，仅选择安全格式并不足够；转换服务、机器人账户及其凭据也必须进行加固和审计。

### 超越 Pickle：二进制头部与“安全”格式

迁移到 `safetensors` 或 `GGUF` 等量化格式消除了许多 pickle 风格的代码执行小工具（gadget），但并**不能**终结供应链风险。解析器仍然需要解释二进制头部、张量元数据以及类图结构。头部解析缺陷、超大元数据或加载器边缘情况仍然是现实的攻击路径；“格式看起来安全”本身不能作为验收标准。

**运维控制（CP 2 / CP 7 / CP 9）：**

- 在加载前使用**序列化 + 头部感知型**扫描器扫描制品（例如在可用时结合 `ModelScan` 与面向 ML-BOM 的扫描器如 [`aisbom-cli`](https://github.com/Lab700xOrg/aisbom)；本仓库还包含一个零依赖的 O(header) 参考辅助脚本 [`scripts/ai_security_scan.py`](../scripts/README.zh.md)，演示栈/备忘录 Pickle 反汇编、ZIP 多态文件（polyglot）/ LFH 与 CD 文件名差异 / CRC-32 异常、`tokenizer_config.json` 和二进制 GGUF 头部中的 HuggingFace `auto_map` 与 Jinja2 `chat_template` SSTI、ONNX `external_data` 路径遍历、NumPy `.npy` 对象数组以及 Safetensors 缓冲区偏移边界检查）。
- 对**不可读 / 混淆**的二进制块执行故障封闭（fail closed）；在 `Evidence Pack` 中记录扫描器标签（例如 `aisbom:unreadable`），并拒绝晋级/部署——参见 [`policies/cp8_cp9_admission`](../policies/zh/cp8_cp9_admission.md)。
- 优先在传统 SBOM 旁生成机器可读的 **ML-BOM / AI-BOM**（CycloneDX 1.6/1.7 主题）（[SBOM 与 AI-BOM](#sbom-与-ai-bom)）。
- 将**硬件支持的溯源**（TEE 证明、机密 GPU / CVM 模式、CPU↔GPU 可信路径）视为高保障部署的新兴深度防护——软件签名仍是基线；TEE 不能替代准入时的 CP 9 验证。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0058` 发布投毒模型（Publish Poisoned Models）
- OWASP AI Exchange：[开发期威胁](https://owaspai.org/go/developmenttime/)
- [供应链模型投毒](https://owaspai.org/go/supplymodelpoison/)
- OpenSSF：安全制品处理与模型扫描指南
- CycloneDX 1.6 — ML/AI BOM 组件（参考性）

**实施指南（本指南）**
- [模型安全控制](#模型安全控制)
- [SBOM 与 AI-BOM](#sbom-与-ai-bom)
- [生命周期控制点 2 - 加载制品](06-pipeline.md#生命周期控制点)（第 6 章）
- [`schemas/`](../schemas/zh/README.md) — 扫描器结果的 Evidence Pack 字段

**运维与范围说明**
- *优先使用 `safetensors` 并在加载前扫描；将格式转换机器人与公共仓库视为不可信的供应链节点；切勿将“非 pickle”等同于“可安全加载”*

## AI 供应链

AI 供应链并不仅限于软件包。该链条还包括数据、基础模型、数据集（`Dataset`）、笔记本（`Notebook`）、训练代码、依赖项、容器、模型仓库以及部署脚本。

| 供应链组件 | 风险 |
|---|---|
| 基础模型 | 投毒、后门（`Backdoor`）或隐藏行为 |
| 公共数据集 | 数据投毒（`Data Poisoning`）或错误标注 |
| 软件依赖项 | 漏洞或域名抢注/误植（`Typosquatting`） |
| 笔记本（`Notebook`） | 密钥泄露或不安全代码执行 |
| 模型仓库（`Model Registry`） | 健康模型被替换为投毒模型 |
| 容器 | 操作系统或已安装工具的漏洞 |
| OCI 模型制品（GGUF / Safetensors 封装包） | 被篡改的权重像镜像一样被发布；错误的摘要被晋级；拉取时遭遇恶意仓库 |

### 作为 OCI 制品的模型（分发层）

某些运行时——尤其是 **Docker Model Runner (DMR)**——将权重作为 **OCI 制品**而非普通容器镜像进行分发。这种打包意图是使用熟悉的仓库工作流（Hub、Harbor、Artifactory、ACR）并配合模型专用的媒体类型，同时将**推理引擎与权重文件分离**。

| 概念 | 安全相关细节 |
|---|---|
| 制品类型 | 配置媒体类型，如 `application/vnd.docker.ai.model.config.v0.1+json`；权重层（例如 GGUF）作为用于 mmap 的单个未压缩文件——而非 tar 镜像层 |
| 模型标识 | **Manifest 摘要**即模型 ID——在 CP 9 处将其视同镜像摘要 |
| 发现机制 | 精选目录（例如 Docker Hub AI Models）以及从 Hugging Face GGUF 源的即时打包会将信任边界扩展至这些发布者 |
| 企业级控制 | 仓库允许列表（例如 Docker Desktop Registry Access Management）限制开发人员可从*哪些仓库*拉取——这是有用的工作站卫生措施，但不能替代签名 |

**控制措施（与 CP 2 / CP 7 / CP 9 对齐）：**

- 在晋级或共享 CI 使用前，按**摘要（digest）**固定，而非浮动标签。
- 应用与其他权重格式相同的加载前扫描要求（[超越 Pickle](#超越-pickle二进制头部与安全格式)）；OCI 打包并不意味着行为安全。
- 在 Evidence Pack / AI-BOM 中将**引擎版本**（llama.cpp / vLLM / …）与**权重摘要**分离。
- 切勿将 DMR（或类似本地运行器）等同于生产集群服务——参见 [附录 E.1.7](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner) 与 [第 16 章](16-kubernetes-deployment-reference.md#docker-model-runner-与集群服务对比)。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0058` 发布投毒模型（Publish Poisoned Models）
- `AML.T0020` 投毒训练数据（Poison Training Data）；SLSA / NIST SSDF：制品溯源与依赖完整性主题
- OpenSSF MLSecOps 白皮书：AI 供应链阶段
- OCI 分发 / 制品指南；Docker 模型 OCI 媒体类型（参考性）

**实施指南（本指南）**
- [全生命周期投毒分类体系](#全生命周期投毒分类体系)
- [SBOM 与 AI-BOM](#sbom-与-ai-bom)
- [数据安全控制](04-data-security-privacy.md)（第 4 章）
- [附录 E.1.7 — 开发者本地推理](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner)

## 全生命周期投毒分类体系

投毒威胁在多个章节中有所描述；本表将其汇总以便于发布规划。详细控制措施仍保留在所链接的章节中——切勿将此表视为第二套威胁目录。

| 投毒类型 | 阶段 | 示例 | 生命周期控制点 | 本指南详情 |
|---|---|---|---|---|
| 训练 / 微调数据投毒 | 开发阶段 | 数据集中的恶意标签 | 2, 3, 4 | [第 4 章数据控制](04-data-security-privacy.md)、[第 12 章映射](12-threat-control-tools-map.md) |
| 开发期模型投毒 | 开发阶段 | 训练环境中权重被篡改 | 3, 4, 7 | [第 5 章模型控制](#模型安全控制)、[第 4 章实验环境](04-data-security-privacy.md#实验环境安全) |
| 供应链模型投毒 | 预发布 / 加载 | 来自仓库的投毒预训练模型 | 2, 3, 9 | [AI 供应链](#ai-供应链)、[SBOM 与 AI-BOM](#sbom-与-ai-bom) |
| 运行时模型投毒 | 生产阶段 | 实时系统中的权重或 I/O 逻辑被修改 | 9, 10 | [第 16 章运行时完整性](16-kubernetes-deployment-reference.md)、部署时签名验证 |
| 增强 / RAG 投毒 | 配置 / 运行时 | 投毒语料库、系统提示词、工具上下文 | 4, 5, 7, 10 | [第 7 章 RAG](07-llm-rag-security.md#rag-摄取安全)、[第 8 章记忆](08-agentic-ai-security.md#记忆投毒) |
| 智能体记忆 / 上下文投毒 | 运行时 | 持久化的投毒会话状态 | 7, 10 | [第 8 章](08-agentic-ai-security.md#记忆投毒) |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0020` 投毒训练数据（Poison Training Data）
- `AML.T0058` 发布投毒模型（Publish Poisoned Models）
- `AML.T0070` RAG 投毒（RAG Poisoning）
- `AML.T0080` AI 智能体上下文投毒（AI Agent Context Poisoning）
- OWASP AI Exchange：[开发期威胁](https://owaspai.org/go/developmenttime/)
- [模型投毒](https://owaspai.org/go/modelpoison/)
- [数据投毒](https://owaspai.org/go/datapoison/)
- [供应链模型投毒](https://owaspai.org/go/supplymodelpoison/)
- [运行时模型投毒](https://owaspai.org/go/runtimemodelpoison/)
- [增强数据操纵](https://owaspai.org/go/augmentationdatamanipulation/)

**实施指南（本指南）**
- [附录 A 威胁参考卡](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)（第 15 章）
- [主控制矩阵](17-appendix-e-implementation-reference.md#e6-主控制矩阵)（附录 E.6）

## 模型窃取与提取路径

模型窃取（`Model theft`）并非单一攻击。请将控制措施映射到与您的威胁模型相匹配的路径：

| 路径 | 机制 | 主要控制措施 | 指南参考 |
|---|---|---|---|
| **模型外泄（Model exfiltration）** | 重复 API 查询重构模型行为 | 速率限制、访问控制、查询监控、水印（辅助） | [第 10 章 SOC](10-monitoring-soc-ir.md)、[第 7 章网关](07-llm-rag-security.md#llm-安全控制) |
| **直接运行时泄露（Direct runtime leak）** | 入侵仓库、GPU 内存或制品存储 | 签名、RBAC、运行时完整性、网络隔离 | [第 5 章签名](#溯源与签名)、[第 16 章](16-kubernetes-deployment-reference.md) |
| **侧信道（Side-channel）** | 时序或资源信号推断模型内部信息 | 租户隔离、速率限制、填充（分词器时序） | [第 7 章多租户](07-llm-rag-security.md#高级多租户加固) |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0024` 通过 AI 推理 API 外泄（Exfiltration via AI Inference API，模型外泄路径）
- OWASP AI Exchange：[模型外泄](https://owaspai.org/go/modelexfiltration/)
- [直接运行时模型泄露](https://owaspai.org/go/runtimemodelleak/)
- [运行时模型机密性](https://owaspai.org/go/runtimemodelconfidentiality/)

**实施指南（本指南）**
- [MITRE ATLAS 映射](12-threat-control-tools-map.md#mitre-atlas-映射)（第 12 章）
- [测试前定义威胁模型](#测试前定义威胁模型)

## MLOps 基础设施漏洞

`MLOps` 平台——例如 `MLflow`、`ClearML`、`Kubeflow`、模型仓库以及笔记本服务器——本身就是攻击面。安全研究（包括 HiddenLayer、JFrog *MLOops*、Contrast Security MLflow 安全公告以及 Trail of Bits）表明：

| 平台 / 攻击向量 | 风险 | 控制措施 |
|---|---|---|
| `MLflow` | `LFI`/路径遍历、访问云凭据 | 补丁修复、网络隔离、认证 |
| `ClearML` | 代理节点（Agent）沦陷与流水线投毒 | 代理加固、制品允许列表 |
| 笔记本服务器（`Notebook Server`） | 任意代码执行、密钥泄露 | `NB Defense`、沙箱、拒绝出站流量 |
| 公共模型仓库（Public `Model Registry`） | 投毒模型、pickle 远程代码执行（RCE） | `ModelScan`、允许列表、签名 |
| ML 中的 `Prefect/Airflow` | 日志或配置中的密钥 | 密钥管理器、日志脱敏 |

“Confused Learning”攻击表明，攻击者可以通过投毒模型或元数据偏转整个训练流水线——甚至在模型到达推理阶段之前。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[开发期威胁](https://owaspai.org/go/developmenttime/)
- MITRE ATLAS：`AML.T0058` 发布投毒模型（Publish Poisoned Models，流水线与仓库投毒）；CVE 邻近平台风险：像对待任何生产应用一样对 MLOps 服务打补丁并进行隔离

**实施指南（本指南）**
- [实验环境安全](04-data-security-privacy.md#实验环境安全)（第 4 章）
- [Kubernetes 部署参考](16-kubernetes-deployment-reference.md)（第 16 章）

**运维与范围说明**
- *平台示例（`MLflow`、`ClearML`、`Kubeflow`、笔记本服务器）反映了已发表的研究与安全公告；请将控制措施映射到您自己的仓库与编排技术栈*

## 面向 ML 的基础设施即代码安全

ML 环境通常运行在 `Kubernetes`、`Terraform` 和云托管服务之上。`DevSecOps` 控制措施也必须应用于 ML 流水线：

| 工具 | 用途 |
|---|---|
| `Checkov` / `tfsec` | 扫描 Terraform 中的错误配置 |
| `terraform-compliance` | IaC 负向测试 |
| `TFlint` | Terraform 静态语法检查（Linting） |
| `Kyverno` / `OPA Gatekeeper` | 集群内策略控制 |
| `NetworkPolicy` | 限制训练/推理 Pod 的出站流量 |

### 参考资料 / 来源映射

**框架与标准**
- NIST SSDF：安全部署与配置管理
- CSA CCM / 面向 ML 工作负载的云加固基线
- OpenSSF：面向 ML 流水线的 DevSecOps 集成

**实施指南（本指南）**
- [MLOps 基础设施漏洞](#mlops-基础设施漏洞)
- [Kubernetes 部署参考](16-kubernetes-deployment-reference.md)（第 16 章）

**运维与范围说明**
- *工具示例（`Checkov`、`Kyverno`、`OPA Gatekeeper`）具有代表性；请选择您的平台团队批准的扫描器与策略引擎*

## SBOM 与 AI-BOM

`SBOM` 列出软件组件。AI 系统需要额外的信息，这些信息可称为 `AI-BOM`。

| 文档 | 内容 |
|---|---|
| `SBOM` | 软件包、版本、依赖项与漏洞 |
| `AI-BOM` | 数据、基础模型、参数、指标、测试、来源与训练证据 |

`SBOM` 可使用 `Syft` 和 `CycloneDX` 等工具生成。对于 `AI-BOM`，还必须记录模型特定信息、数据集、制品以及 AI 组件；`cdxgen`（`aibom` 命令）和 `OWASP AIBOM Generator` 等工具可用于该领域。

`CycloneDX 1.7` 标准（于 2025 年发布，并获批成为 `ECMA-424` 第二版）正式支持 `ML-BOM`，能够将模型作为组件记录，并包含每个权重文件的哈希值以及数据集版本。实践建议是将 `ML-BOM` 生成作为模型晋级流程的一部分——正如容器构建流水线中的 `SBOM` 生成一样。命令和可执行示例见第 12 章。

NIST 的《Cyber AI Profile》（IR 8596 初步草案）在 `GV.SC-02` 下提及了 **AI 软件物料清单（AI SBOM）**，并强调**数据溯源应与软件和硬件来源同等重视**（`GV.SC-01` 安全考量）。请将数据集血缘和同意/使用约束作为 Evidence Pack 中的一等供应链证据——而不仅仅是软件包列表。注意：在 iprd 表格中，AI SBOM 的建议安全优先级为 **3**（透明度），而数据即供应链的主题在 `GV.SC` 的其他条目中具有更高的安全优先级。

### 参考资料 / 来源映射

**框架与标准**
- CycloneDX 1.7 / ECMA-424：`ML-BOM` 与 AI 组件元数据
- SPDX：软件依赖项的 SBOM 基线
- OpenSSF / OWASP AIBOM Generator：AI 专用物料清单实践
- NIST IR 8596 iprd：Cyber AI Profile — AI SBOM / 数据即供应链主题（`GV.SC`）

**实施指南（本指南）**
- [工具映射 - SBOM/AI-BOM 生成](12-threat-control-tools-map.md)（第 12 章）
- [生命周期控制点 2 和 9](06-pipeline.md#生命周期控制点)（第 6 章）
- [第 11 章 — Cyber AI Profile](11-governance-evidence.md#nist-网络-ai-配置文件csf-映射)

## 安全验收标准

在模型发布之前，必须定义可量化且可审查的标准。

> 重要提示：下表中的数字**仅作示例**，必须根据威胁模型、应用敏感度以及各组织的真实基线进行调整。这些数值并不适用于所有系统；对于高风险信用评分模型可能更严格，而对于低风险内部工具则可能更宽松。

| 标准 | 示例验收条件 |
|---|---|
| 攻击成功率（`Attack Success Rate`） | 相对于基线增幅不得超过 2% |
| 干净数据准确率下降（`Clean Accuracy Drop`） | 在干净数据上的准确率下降不得超过 1% |
| 迁移率（`Transfer Rate`） | 基于代理模型构建的攻击对主模型的成功率最高不得超过 5% |
| 后门激活（`Backdoor Activation`） | 隐藏行为激活必须为零 |
| 严重漏洞（`Critical Vulnerability`） | 制品（`Artifact`）中不允许存在严重漏洞 |
| 模型签名 | 模型与证据必须使用有效密钥进行签名 |
| 量化后安全性复测 | 量化后的模型制品（`AWQ`、`GPTQ`、`GGUF`、`INT4`）必须在量化权重上通过 `CP 7` 安全性/对齐评估套件（`modelArtifact.quantizationReEvaluated`） |

如果任何标准超出所定义的阈值，模型不得进入生产环境（`Production`），必须执行加固或重新训练。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：测量 / 管理（Measure / Manage，验收阈值与风险处置）
- OWASP ML Top 10（草案）：部署前验证主题
- OWASP AISVS v1.01：`C3.2.2`（在量化后重新评估安全性与对齐度）

**实施指南（本指南）**
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
- [控制点 7 测试验收条件](06-pipeline.md#控制点-7-测试验收条件)
- [什么是 Evidence Pack？](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）

**运维与范围说明**
- *表中的阈值仅作示例；请根据威胁模型和基线调整 `ASR`、准确率下降和后门标准*

## 溯源与签名

每个发布的模型都必须可追溯。必须能够回答以下问题：

- 模型是基于哪些数据构建的？
- 使用了哪个版本的训练代码？
- 是谁批准发布的？
- 运行了哪些测试？
- 模型的哈希值和数字签名是什么？
- 模型在发布路径中是否遭到篡改？

在模型签名方面，除了 `Cosign` 等通用工具外，现在还有由 `OpenSSF`、`NVIDIA` 和 `HiddenLayer` 联合为 ML 模型打造的专用工具 `sigstore/model-transparency`（`model-signing` 包）。该工具支持基于身份的无密钥签名（`OIDC`），降低了长期私钥管理负担（仍需身份提供商信任与验证策略），并可将签名事件记录在公共 `Rekor` 透明日志中以便审计（命令见第 12 章）。

> **机密性与私有溯源：** 公共透明日志会暴露签名元数据和制品哈希。对于专有模型或受监管环境，请使用 **in-toto Statement v1 + DSSE + Witness + 私有 Archivista** 实例（或私有 OCI/对象锁仓库），而非公共 Rekor 日志——参见 [in-toto、Witness 与 Archivista 指南](../references/zh/INTOTO-WITNESS-ARCHIVISTA.md)，并在 `Evidence Pack` 中记录存储位置。

在某些场景中，还可以使用水印（`Watermarking`）在模型或其输出中嵌入可识别的标记。该机制有助于证明所有权、识别被复制的模型或追踪未授权使用，但它属于辅助控制措施，不能替代数字签名或溯源追踪（`Provenance Tracking`）。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF `sigstore/model-transparency` 与 Cosign 签名实践；SLSA：构建与发布溯源证明
- NIST SSDF：完整性验证主题

**实施指南（本指南）**
- [生命周期控制点 9 - 完整性与溯源](06-pipeline.md#生命周期控制点)（第 6 章）
- [签名命令与工具映射](12-threat-control-tools-map.md)（第 12 章）

**运维与范围说明**
- *当公共透明日志（`Rekor`）会暴露专有模型元数据时，请使用私有证明存储库*

## 安全评估输出

在安全评估结束时，必须随模型一起存储一份 `Evidence Pack`。该证据包至少包括：

- 完整的对抗测试报告
- 指标结果，如 `ASR`、`Accuracy` 和 `Clean Accuracy Drop`
- 安全测试套件（`Security Test Suite`）的精确版本
- 模型哈希与数字签名
- 已定义的威胁模型文档
- 与构建和发布过程相关的证明（Attestation）

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：测量（Measure，有文档记录的评估证据）
- ISO/IEC 42001：AI 系统的技术文档与记录

**实施指南（本指南）**
- [什么是 Evidence Pack？](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [安全验收标准](#安全验收标准)
- [测试前定义威胁模型](#测试前定义威胁模型)

## 联邦学习

如果系统采用联邦学习（`Federated Learning`），还会产生特定的威胁。在此架构中，原始数据保留在各节点上，仅交换模型更新；但恶意节点可能会发送投毒的更新，或试图推断其他参与方的信息。

| 控制项 | 目的 |
|---|---|
| 安全聚合（`Secure Aggregation`） | 中心服务器仅能看到聚合后的更新结果。 |
| 客户端证明（`Client Attestation`） | 验证参与节点的身份与安全态势。 |
| 抗拜占庭攻击（`Byzantine Attacks`）能力 | 限制恶意或错误更新的影响。 |
| 审计追踪（`Audit Trail`） | 记录节点参与情况、更新内容及聚合决策。 |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：`AML.T0020` 投毒训练数据（Poison Training Data，投毒客户端更新）
- NIST AI RMF：映射 / 管理（Map / Manage，分布式训练风险）；抗拜占庭聚合与安全聚合仍是活跃研究领域；请将客户端证明与更新验证视为强制性运维控制

**实施指南（本指南）**
- [全生命周期投毒分类体系](#全生命周期投毒分类体系)
- [数据安全控制](04-data-security-privacy.md)（第 4 章）

## 密钥与机密管理

AI 模型和流水线通常涉及 API 密钥、模型仓库（`Model Registry`）凭据、模型签名密钥和云服务令牌。这些信息绝不能存储在代码、笔记本、镜像、配置文件或模型包中。

推荐控制措施：

- 使用密钥管理器（`Secret Manager`）或 `KMS`，如 `Vault`、`AWS Secrets Manager`、`AWS KMS`、`Azure Key Vault` 或 `Google Cloud KMS`
- 为模型 API 密钥设置代理网关（API 密钥代理模式）：智能体和流水线调用持有凭据的网关；它们绝不直接获取原始密钥，从而在发生泄露时能够立即启用紧急熔断开关（kill switch）
- 对所有凭据应用最小权限原则
- 将模型签名密钥保存在代码仓库和流水线之外
- 记录所有机密的查看、使用、轮换和删除操作
- 在发生泄露或服务下线时快速轮换并吊销密钥

### 参考资料 / 来源映射

**框架与标准**
- OWASP 机密管理备忘单（Secrets Management Cheat Sheet，通用机密处理基线）
- NIST 密钥管理指南（基于 KMS 的签名与 API 凭据）
- CSA CCM：身份与凭据管理主题

**实施指南（本指南）**
- [实验环境安全](04-data-security-privacy.md#实验环境安全)（第 4 章）
- [LLM 安全控制 - API 密钥代理](07-llm-rag-security.md#llm-安全控制)（第 7 章）

**运维与范围说明**
- *API 密钥代理与网关模式为推荐部署形态；请结合贵组织的密钥管理器实现熔断开关与轮换机制*

## 实践原则

任何匿名、未签名、来源不明且未经安全测试的模型都不应进入生产环境（`Production`）。模型必须像敏感容器镜像或软件包一样可控。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF 模型签名指南
- 面向 ML 制品的 SPDX/SBOM 实践

**实施指南（本指南）**
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
