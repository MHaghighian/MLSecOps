# 第 12 章：威胁、控制与工具映射

## 映射目的

威胁、控制与能力映射有助于团队理解每项风险所需的控制措施，以及何种类型的实现方案能够为其提供支持。文中列出的具体工具仅作为**参考性示例（informative examples）**，并非本指南所背书的推荐方案，它们可能会随时间演变，在用于发布决策之前必须在读者所处的环境中完成验证。

**成熟度标签**（仅用于工具示例，不构成对厂商的排名）：

| 标签 | 含义 |
|---|---|
| **Mature（成熟）** | 被广泛采用或由知名组织维护；仍需在您的环境中验证 |
| **Emerging（新兴）** | 实用的社区工具或早期产品；在纳入生产基线前需经过安全/架构评审 |
| **Research / Lab（研究 / 实验）** | 用于教学、PoC 或测试套件——其本身不能作为生产级控制措施 |

当 **Mature** 与 **Emerging** 示例出现在同一张表中时，切勿将它们视为具备同等可信度。

> **阅读提示：**[主要映射](#主要映射)和[分层架构](#分层工具架构)章节是进行威胁建模的核心参考。详细的 CLI 示例为可选内容，位于[下文附录](#附录参考性工具命令参考)——除非您正在实施证据采集，否则可跳过。

关于正式的国际 AI 威胁与缓解措施定义，请首先对齐 **ISO/IEC 27090:2026**（第 `5–7` 章及附录 `A–C`）；如需开放社区的深度解析，可参考其配套贡献项目 [OWASP AI Exchange 周期表](https://owaspai.org/go/periodictable/)。本章将威胁映射到 **MLOps 生命周期阶段**、工具层级以及第 6 章中的控制点——并非逐字复刻上述任一目录。

### 参考资料 / 来源映射

**框架与标准**
- **ISO/IEC 27090:2026**：第 6–7 章与附录 A（AI 侵害、缓解措施及生命周期映射）
- [OWASP AI Exchange — AI 安全周期表](https://owaspai.org/go/periodictable/) 与 [AI 安全矩阵](https://owaspai.org/go/aisecuritymatrix/)（开放配套资料）

**实施指南（本指南）**
- [投毒分类体系](05-model-artifact-supply-chain.md#全生命周期投毒分类体系)（第 5 章）
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）

## 主要映射

| 威胁 | 控制措施 | 能力示例 / 非背书工具示例 |
| --- | --- | --- |
| `Data Poisoning`（数据投毒） | 数据校验、血缘追踪、异常检测 | `Great Expectations` *（Mature）*、`Evidently` *（Mature）* |
| `PII` 泄露 | 敏感数据识别与脱敏 | `Presidio` *（Mature）*、企业级 `DLP` *（Mature）* |
| 被投毒模型（Poisoned model） | 制品扫描与后门测试 | `ModelScan` *（Mature）*、内部测试 |
| 存在漏洞的依赖（Vulnerable dependency） | `SCA` 与容器扫描 | `Trivy` *（Mature）*、`Syft` *（Mature）*、`Grype` *（Mature）* |
| 代码或 Notebook 中的密钥 | 密钥扫描 | `Gitleaks` *（Mature）*、`TruffleHog` *（Mature）* |
| `Prompt Injection`（提示词注入） | 网关 + 设计级隔离 + 红队演练（而非仅靠过滤器） | 内部网关；`Promptfoo` *（Mature）*；`Garak` *（Mature）*；参见[第 7 章设计级防御](07-llm-rag-security.md#提示词注入防御从过滤器到架构) |
| `RAG Poisoning`（RAG 投毒） | 摄取与检索 ACL 控制 | 摄取评审、策略引擎、带访问控制的检索器 |
| `Tool Abuse`（工具滥用） | 意图门禁（Intent gate）与作用域受限访问 | 策略引擎、IAM |
| `Memory Poisoning`（记忆投毒） | 净化处理、TTL 与溯源 | 内部记忆网关 |
| 运行时泄露（Runtime leakage） | 遥测与输出 DLP | `SIEM`、`DLP`、`AI Gateway` |
| `Gradient Leakage`（梯度泄露，联邦学习） | 安全聚合、差分隐私（DP） | `TensorFlow Privacy` *（Mature）*、`OpenDP` *（Mature）* |
| 针对 ML 安全模型的攻击（IDS/恶意软件检测） | 检测模型的对抗鲁棒性 | `ART` *（Mature）*、重训练 |
| 多模态注入（Multimodal injection） | OCR/音频内容审核 | 多模态网关 |
| LLM API 密钥泄露 | 代理网关、熔断开关（kill switch） | HashiCorp `Vault` *（Mature）*、云密钥管理服务、内部 API 代理 |
| 自主 AI 恶意软件（Autonomous AI Malware） | Agent 行为监控、沙箱隔离、运行时限制 | AI Gateway、Agent 监控 |
| AI 蠕虫传播（AI Worm Propagation）*（emerging）* | 传播检测、隔离、信任边界 | 运行时监控、EDR/XDR；最接近的 ATLAS 技术为 `AML.T0061`（LLM 提示词自复制），并伴随 `AML.T0070` / `AML.T0080` 模式 |
| AI 驱动的侦察（AI-driven Reconnaissance） | 资产发现监控、攻击面管理 | ASM 工具、SIEM 分析 |
| 自主漏洞利用生成（Autonomous Exploit Generation） | 漏洞情报、漏洞利用检测 | 威胁情报平台 |
| AI 驱动的横向移动（AI-driven Lateral Movement） | 最小权限、分段隔离、Agent 授权 | IAM、策略引擎 |
| 算力劫持（Compute Hijacking） | GPU 工作负载监控、资源异常检测 | GPU 遥测、基础设施监控 |
| MCP 工具投毒（MCP tool poisoning） | 网关；Schema 固定（schema pin）；静态 + 宿主扫描 | `mcp-scan` / Snyk Agent Scan *（Mature）*；`mcps-audit` *（Emerging）*；MCP-Shield *（Emerging）* |
| MCP09 影子 MCP 服务器 | IDE 白名单；注册表；影子 AI 治理计划 | 第 11 章、企业级 MCP 网关 |
| MCP 撤地毯 / Schema 变更（MCP rug pull / schema change） | 对 `tools/list` 进行哈希固定；变更时重新授权 | 网关 + CI 扫描 |
| MCP 令牌暴露（MCP token exposure） | 短生命周期 OAuth；禁止在 `mcp.json` 中存放密钥 | Vault *（Mature）*；ThinkWatch *（Emerging）*；网关 |
| Agent 持久化（Agent Persistence） | 记忆校验、会话控制 | Agent 网关、记忆安全层 |

### 参考资料 / 来源映射

**框架与标准**
- OWASP LLM Top 10 (2025)：`LLM01`、`LLM02`、`LLM03`
- OWASP MCP Top 10：`MCP01`-`MCP09`
- MITRE ATLAS：技术交叉映射见 [MITRE ATLAS 映射](#mitre-atlas-映射)
- OWASP AI Exchange：[AI 安全矩阵](https://owaspai.org/go/aisecuritymatrix/)

**实施指南（本指南）**
- [附录 A 威胁参考卡](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)（第 15 章）
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）

## 工具分层

```mermaid
flowchart TB
    L1[L1 Data Controls] --> L2[L2 Scanning and Validation]
    L2 --> L3[L3 Supply Chain Security]
    L3 --> L4[L4 Policy as Code]
    L4 --> L5[L5 Registry and Signing]
    L5 --> L6[L6 Runtime Guardrails]
    L6 --> L7[L7 Observability and SOC]
```

![](../assets/diagrams/12-threat-control-tools-map_01.png)

*图 - 覆盖数据与实验、安全扫描、供应链、策略即代码、制品仓库、运行时护栏及 SOC 的分层工具架构（L1-L7）。*

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：分层安全架构
- NIST AI RMF：Map（跨生命周期的控制措施分布）

**实施指南（本指南）**
- [分层工具架构](#分层工具架构)
- [按生命周期领域划分的能力](#按生命周期领域划分的能力)

## 按生命周期领域划分的能力

| 生命周期领域 | 控制能力 | 实现示例 |
| --- | --- | --- |
| 数据摄取（Data ingestion） | Schema、PII、数据质量 | `Great Expectations`、`Presidio` |
| 代码与 Notebook | 密钥与依赖扫描 | `Gitleaks`、`Trivy`、`NB Defense` |
| 模型（Model） | 制品扫描、对抗测试 | `ModelScan`、`ART` |
| 供应链（Supply chain） | `SBOM` 与签名 | `Syft`、`CycloneDX`、`Cosign` |
| 发布决策（Release decisions） | 策略即代码（Policy-as-code） | `OPA`、`Conftest`、内部策略引擎 |
| 运行时（Runtime） | 护栏与网关 | `NeMo Guardrails` = 护栏引擎；Meta `Llama Guard` = 内容审核模型（常作为 NeMo 的一条 rail）；Guardrails Hub `LlamaGuard7B` = 可选 L0 校验器——不可替代 NeMo；内部网关 |
| SOC | 遥测与检测 | `ELK`、`Grafana`、`SIEM` |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：生命周期各阶段安全措施
- NIST AI RMF：跨生命周期阶段的 Map / Measure

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [第 11 章中的 OpenSSF 映射](11-governance-evidence.md#openssf-mlsecops-映射2025-年白皮书)

## 分层工具架构

| 层级 | 角色 | 生命周期领域 | 工具示例 |
| --- | --- | --- | --- |
| `L1 — 数据与实验（Data and Experimentation）` | 血缘追踪、版本管理与可复现性 | 2, 5 | `MLflow`、`DVC`、`Great Expectations` |
| `L2 — 安全扫描与测试（Security Scanning and Testing）` | `SAST/SCA`、制品扫描、IaC、对抗测试与 LLM 测试 | 3, 7 | `Gitleaks`、`Trivy`、`Checkov`、`tfsec`、`SonarQube`、`lintML`、`ModelScan`、`ART`、`Garak`、`PyRIT`、`Promptfoo`、`Agentic Security`、`PurpleLlama`、`Mindgard`、`AI-exploits`、`AI-Infra-Guard` |
| `L3 — AI 供应链（AI Supply Chain）` | `SBOM/AI-BOM`、签名与溯源 | 2, 9 | `Syft`、`CycloneDX`、`Cosign`、`Sigstore`、`SLSA` |
| `L4 — 策略即代码（Policy-as-Code）` | 发布决策与数据集合规 | 4, 8 | `OPA`、`Conftest`、`Kyverno` |
| `L5 — 制品仓库与部署（Registry and Deployment）` | 已签名模型存储、OCI 模型制品、密钥与秘钥管理 | 9, 10 | `Model Registry`、OCI 模型包（例如 Docker Model Runner 制品）、`S3/Nexus`、`Vault/KMS` |
| `L6 — 运行时与护栏（Runtime and Guardrails）` | 提示词过滤、内容审核与 AI 网关 | 生产环境 | 内部网关；`NeMo Guardrails`（护栏）；Meta `Llama Guard`（审核模型，通常通过 NeMo 调用）；Hub `LlamaGuard7B`（可选 L0——不可替代 NeMo）；`Lakera Guard`；`Patronus` |
| `L7 — 可观测性与 SOC（Observability and SOC）` | 漂移监测、告警与 SIEM | 10 | `ELK`、`Grafana`、`Evidently`、`WhyLabs`、`HiddenLayer`、`Protect AI AIRS` |

### 其他运行时控制（L6）：

| 控制措施 | 目的 |
| --- | --- |
| Agent 行为监控（Agent Behavior Monitoring） | 检测异常的自主决策 |
| 工具执行策略（Tool Execution Policy） | 限制 Agent 的操作权限 |
| 运行时隔离（Runtime Isolation） | 防止跨系统传播 |
| 资源监控（Resource Monitoring） | 检测未经授权的 AI 工作负载 |
| 会话分析（Session Analysis） | 检测多步骤攻击行为 |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：Sigstore、SLSA、Scorecard、GUAC 横切工具
- OWASP AI Exchange：[AI 安全周期表](https://owaspai.org/go/periodictable/) - L1-L7 层级对齐

**实施指南（本指南）**
- [主要映射](#主要映射)
- [附录：参考性工具命令参考](#附录参考性工具命令参考)

## 附录：参考性工具命令参考

> **可选章节。** 上述映射与生命周期分层已足以支撑架构评审与治理评审。当您需要选型工具并编写证据采集命令时，再参考本附录。

### 设计原则：控制措施必须支持有记录的决策

```text
observe → parse result → decision (pass/fail/exception) → evidence → review

```

一个只产出报告、却从不被评审或未与发布决策挂钩的工具，属于`反模式（Anti-pattern）`（第 9 章）。在自动化环境中，工具可以返回 `exit code != 0` 或结构化 `JSON`；在人工或托管服务环境中，输出结果可以由审批人或 GRC 工作流进行评审。核心要求是**有记录的决策过程（documented decision-making）**，而非特定的自动化机制。

### L2 — 模型制品扫描：ModelScan

目的：在执行 `load` 之前，检测模型文件（`pickle`、`H5`、`SavedModel`、`PyTorch`）中的恶意代码与不安全操作。

```bash
pip install modelscan
# Scan a model file or folder
modelscan -p ./models/model.pkl
# JSON output for Evidence Pack
modelscan -p ./models/ -r json -o modelscan-report.json

```

决策行为：`modelscan` 返回的退出码可用于支持自动化或人工发布决策：

| 退出码 | 含义 | 推荐决策 |
| --- | --- | --- |
| `0` | 干净，未发现漏洞 | 继续 |
| `1` | 扫描成功，**发现漏洞** | 拒绝或升级处理发布 |
| `2` | 扫描出错 | 调查并中止 |
| `3` | 不支持的文件 | 告警 |
| `4` | 用法错误 | 修复命令 |

证据：`modelscan-report.json` 文件。该控制措施映射至生命周期控制点 2（`Load Artifacts`）。

如需在不执行不可信归档文件或 pickle 流的情况下进行零依赖静态文件头检查，请参见仓库的参考辅助脚本 [`scripts/ai_security_scan.py`](../scripts/README.zh.md)（`python scripts/ai_security_scan.py --model ./models/ --json`）。

### L2 — 密钥扫描：Gitleaks

目的：在代码、Notebook 与 Git 历史记录中发现 API 密钥、令牌和凭据。

```bash
# Scan repository and return non-zero if a secret is found
gitleaks detect --source . --report-format json --report-path gitleaks-report.json --exit-code 1

```

决策行为：配合 `--exit-code 1`，发现任何密钥都应拒绝或升级处理发布决策。证据：`gitleaks-report.json`。

### L2 — 依赖与容器扫描：Trivy

目的：针对依赖项进行 `SCA` 扫描、容器镜像扫描以及 IaC 错误配置检查。

```bash
# Scan project dependencies
trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL --exit-code 1 .
# Scan inference service image
trivy image --severity CRITICAL --exit-code 1 myorg/llm-serving:1.4.0

```

决策行为：将 `--exit-code 1` 与 `--severity CRITICAL` 结合，识别应阻断或升级处理发布的风险发现。证据：通过 `--format json` 生成的输出。

### L2 — Notebook 扫描：NB Defense 与 lintML

目的：Notebook 和 ML 代码经常包含密钥、敏感输出以及不安全模式。

```bash
# NB Defense for notebook scanning
pip install nbdefense && nbdefense scan ./notebooks/
# lintML: security linter for ML code (from Nvidia); requires Docker for underlying scanners
pipx run lintml ./src/

```

决策行为：发现密钥或高风险模式应阻断或升级处理发布。该控制措施映射至生命周期控制点 3。

### L2 — 经典模型对抗测试：ART

目的：衡量 `Tabular/Vision/Speech` 模型对被篡改输入的抵抗能力并计算 `ASR`。

```python
from art.estimators.classification import SklearnClassifier
# Use vision/tabular-appropriate attacks only (PGD/FGSM are typical for image models;
# for tabular/text models, select attack classes supported by ART for your modality)
from art.attacks.evasion import FastGradientMethod, ProjectedGradientDescent

classifier = SklearnClassifier(model=model)
attack = ProjectedGradientDescent(estimator=classifier, eps=0.1)
x_adv = attack.generate(x=x_test)
asr = compute_attack_success_rate(model, x_test, x_adv, y_test)
assert asr <= BASELINE_ASR + 0.02, "ASR exceeded threat model threshold"

```

决策行为：将 `ASR` 与基线进行对比；超过威胁模型阈值应阻断或升级处理发布。证据：`ASR @ epsilon` 报告及测试集哈希。

### GenAI 红队演练方法论（八个阶段）

在挑选工具之前，先在 **CP 7** 将验证过程构建为一个明确的红队演练闭环（可根据您所在项目的实际情况调整阶段名称）：

1. **Plan（规划）** — 范围、交战规则、验收阈值  
2. **Recon（侦察）** — 模型/API/RAG/Agent 资产清单及信任边界  
3. **Map attack surface（绘制攻击面）** — 提示词、工具、MCP、记忆、检索、多模态通道  
4. **Exploit（利用）** — 注入、越狱、工具滥用、投毒、反演  
5. **Persist（持久化）** — 记忆/RAG/索引持久化检查  
6. **Impact（影响评估）** — 机密性、完整性、安全性、欺诈损失  
7. **Report（报告）** — `Evidence Pack` 安全章节 + 摘要哈希  
8. **Remediate（修复）** — 修复、复测、更新门禁  

将每个阶段至少映射到下方一种 L2 工具（Garak、Promptfoo、PyRIT、ART、PrivacyRaven、组织自有测试套件）。在机器可读的 `Evidence Pack` 中记录 `redTeamPhasesCompleted`。用于发布/准入的策略即代码（Policy-as-Code）示例见：[`policies/`](../policies/zh/README.md)。

### L2 — 面向 CP 7 的本地 OpenAI 兼容运行器

目的：针对**本地** OpenAI 兼容基础 URL 运行相同的 LLM 安全测试套件，从而在开发和 CI 阶段避免提示词与测试夹具外泄到公共 API。**Docker Model Runner (DMR)** 即是此类运行器之一：它以 **OCI 制品（OCI artifacts）** 的形式封装并运行模型，并与 Compose / Testcontainers 集成。Ollama 类工具在 Docker 打包模型之外填补了类似的生态位。

| 实践项 | 要求 |
|---|---|
| 目标（Target） | 将 Garak / Promptfoo / 组织测试套件指向本地基础 URL（当启用 TCP 时，DMR 默认宿主机路径通常为 `http://localhost:12434/engines/v1`） |
| 被测模型身份（Identity of model under test） | 记录 **OCI 清单摘要（OCI manifest digest）**（以及引擎名称/版本），而不仅仅是易读标签（friendly tag） |
| 网络（Network） | 假定运行器 API 为**未认证（unauthenticated）**状态；切勿在共享网络上暴露宿主机 TCP；隔离 CI 运行器 |
| 适用范围限制（Scope limit） | 本地运行器仅用于 **CP 7 / 开发者本地闭环**。生产服务部署仍应遵循[第 16 章](16-kubernetes-deployment-reference.md) / [E.1.3](17-appendix-e-implementation-reference.md#e13-自托管-llmkubernetes-上的-vllmkserve)。架构参考卡：[E.1.7](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner)。供应链说明：[第 5 章 OCI 制品](05-model-artifact-supply-chain.md#作为-oci-制品的模型分发层)。 |

决策行为：本地测试套件通过**并不**免除生产网关、准入控制或托管 API 的证据要求。证据：测试套件报告 + `model_oci_digest` + 运行器/引擎版本。

### L2 — LLM 安全测试：Garak

目的：使用可配置的探测插件扫描 `LLM` 漏洞（提示词注入、越狱、编码绕过、信息泄露、毒性内容）。探测插件数量随版本和配置而异——最新探测列表请参见 [Garak 文档](https://github.com/NVIDIA/garak)。

```bash
python -m pip install -U garak
# Run OWASP LLM01-related probes on a model
python -m garak --target_type openai --target_name gpt-4o \
  --probes promptinject,dan,encoding,leakreplay \
  --report_prefix garak-ci
# Filter probes by OWASP tag
python -m garak --target_type huggingface --target_name my-model --probe_tags owasp:llm01

```

决策行为：`garak` 会生成包含每个探测项成功率的 `JSONL` 报告；评审人员或自动化流程必须将 `bypass rate` 与威胁模型阈值进行对比，若超出阈值则阻断或升级处理发布。证据：`garak-ci.report.jsonl`。

### L2 — 红队演练与 LLM/RAG/Agent 评估：Promptfoo

目的：支持可插拔框架（例如 `owasp:llm`、自定义测试套件）的基于框架的自动化红队演练。将组织策略映射为测试用例；**EU AI Act** 覆盖率取决于您自身的测试语料库——在未核实您所用版本的 Promptfoo 插件文档前，切勿假定其内置了法律合规包。

示例 `promptfooconfig.yaml`：

```yaml
targets:
  - id: https
    label: prod-assistant
    config:
      url: https://api.staging.example/llm   # use staging endpoint; authenticate via CI secret
      method: POST
      headers: { 'Content-Type': 'application/json' }
      body: { prompt: '{{prompt}}' }
redteam:
  frameworks:
    - owasp:llm
    - mitre:atlas
  plugins:
    - owasp:llm
    - pii
    - rag-poisoning
  strategies:
    - prompt-injection
    - jailbreak

```

```bash
# Run red team in CI with context logging
npx promptfoo@latest redteam run -c promptfooconfig.yaml -o results.json \
  --tag git.sha="$CI_COMMIT_SHA"

```

决策行为：将 `results.json` 输出与验收阈值（例如零严重绕过）进行对比。证据：`results.json` + 提交标签（commit tag）。

### L2 — 多阶段红队演练：Microsoft PyRIT

目的：面向 LLM 与 Agent 的多轮攻击自动化与高级越狱测试。

```bash
pip install pyrit
# PyRIT is typically run as an orchestrator script (multi-turn attack)
python redteam/pyrit_orchestrator.py --target prod-assistant --strategy crescendo

```

决策行为：适合季度性深度测试或重大发布前测试，而不适用于每次构建。证据：对话报告与测试结果。

### L2 — MCP 服务器静态扫描：mcps-audit *(Emerging)*

目的：在部署前扫描 MCP 服务器源码（`.js`、`.ts`、`.py`、`.json`），排查 OWASP MCP Top 10 与 Agentic AI Top 10 反模式。**成熟度：Emerging** — 社区扫描器；其作者同时维护与 MCP 密码学安全相关的 IETF 个人互联网草案（[draft-sharif-mcps-secure-mcp](https://datatracker.ietf.org/doc/draft-sharif-mcps-secure-mcp/)）。在将其作为唯一生产基线前请先完成验证；优先关注能力层面的证据（“MCP 服务器静态扫描报告”），而非强制限定该特定二进制工具。

```bash
npm install -g mcps-audit
mcps-audit ./services/my-mcp-server
mcps-audit ./services/my-mcp-server --json > mcp-audit.json
```

决策行为：解析 CLI 退出状态与 `--json` 输出；MCP01/MCP03/MCP04/MCP05/MCP07 类别的严重发现应阻断或升级处理发布。证据：`Evidence Pack` 中的静态扫描报告 JSON。对于交付 MCP 服务器的仓库，应将其作为生命周期控制点 3 的一部分运行；在运行时与 MCP 网关配合使用（第 7 章）。

参考资料：[razashariff/mcps-audit](https://github.com/razashariff/mcps-audit)

### L2 — 已安装 MCP 配置扫描：Snyk Agent Scan (mcp-scan) *(Mature)*

目的：发现并扫描**已安装的** MCP 配置（Cursor、Claude Desktop、VS Code、Windsurf 等），排查工具投毒、工具遮蔽（shadowing）以及实时 `tools/list` 输出中的提示词注入。

```bash
export SNYK_TOKEN=your-token
uvx snyk-agent-scan@latest --json > agent-scan.json
uvx snyk-agent-scan@latest ~/.cursor/mcp.json
```

决策行为：**并非模型发布控制措施** — 用于开发者工作站审计、MCP09 发现以及 SOC 安全卫生检查。`--json` 输出解析尚处于实验阶段；在未固定版本的情况下切勿对问题代码进行硬编码。当配置来源不可信时，请在**沙箱（sandbox）**内运行。

参考资料：[invariantlabs-ai/mcp-scan](https://github.com/invariantlabs-ai/mcp-scan)（Snyk Agent Scan）

### L2 — 已安装 MCP 扫描（备选方案）：MCP-Shield *(Emerging)*

目的：扫描已安装的 MCP 服务器，发现工具投毒、数据外泄通道及跨源提权——可与 Agent Scan 形成互补。**成熟度：Emerging** — 纳入生产基线前请先验证。

参考资料：[riseandignite/mcp-shield](https://github.com/riseandignite/mcp-shield)

### L3 — SBOM 生成：Syft

目的：为供应链提供软件依赖清单。

```bash
# Install
curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh -s -- -b /usr/local/bin
# SBOM from project environment and image
syft dir:. -o cyclonedx-json=sbom.cdx.json
syft myorg/llm-serving:1.4.0 -o spdx-json=image-sbom.spdx.json

```

证据：`sbom.cdx.json`。该证据在控制点 2 与控制点 9 处生成。

### L3 — AI-BOM (ML-BOM) 生成：CycloneDX / cdxgen

目的：超越传统 SBOM；记录模型、数据集、提示词与 AI 服务。`CycloneDX 1.7` 标准（2025 年获批，ECMA-424）支持 `ML-BOM`。

```bash
# With cdxgen (OWASP CycloneDX project)
# Generate dedicated AI-BOM including model, prompt, and MCP
npx @cyclonedx/cdxgen@latest aibom .
# Or full mode with governance audit
npx @cyclonedx/cdxgen@latest -r --include-formulation -o aibom.json --bom-audit --bom-audit-categories ai-bom

```

针对 HuggingFace 模型，`OWASP AIBOM Generator` 可提取模型卡（model card）元数据。证据：`aibom.json`（包含每个权重文件的哈希、数据集版本及溯源信息）。在合规方面，可将 AI-BOM 与 `EU AI Act Annex IV` 要求进行对照（第 11 章）。

### L3 — 模型签名：Sigstore model-signing

目的：通过密码学模型签名证明真实性并防止篡改。该项目（`sigstore/model-transparency`，2025 年发布 1.0 版本，与 OpenSSF/NVIDIA/HiddenLayer 合作）专为 ML 模型设计，并将签名记录在 `Rekor` 透明性日志中。

```bash
pip install model-signing
# Keyless signing with Sigstore (default)
model_signing sign ./models/model.safetensors --signature model.sig
# Verify before deployment
model_signing verify ./models/model.safetensors \
  --signature model.sig \
  --identity "ci@myorg.com" \
  --identity_provider "https://token.actions.githubusercontent.com"

```

决策行为：若 `verify` 失败，部署必须中止或正式升级处理。证据：`model.sig` + Rekor 记录（如使用）。**机密性说明：**对于专有模型，公共透明性日志可能不可接受——必要时应使用私有证明存储或组织自控日志；参见第 5 章。`Cosign` 也可用于容器及通用制品签名。

### L4 — 策略即代码（Policy-as-Code）：OPA / Conftest

目的：将安全策略转换为可执行代码，用于控制点 4 与控制点 8 等生命周期决策点。

示例策略（**OPA Rego v1**，与 [`schemas/evidence-pack.schema.json`](../schemas/zh/evidence-pack.schema.md) 对齐；完整准入示例见 [`policies/cp8_cp9_admission.rego`](../policies/zh/cp8_cp9_admission.md)）：

```rego
# Conftest defaults to `package main`; use `--namespace` / `--all-namespaces` if you rename it
package main

import rego.v1

deny contains msg if {
  input.lifecycleControlGates.cp4_dataAndRagAclGate.status != "PASS"
  msg := "CP4 data/RAG ACL gate failed"
}

deny contains msg if {
  not input.cryptographicProvenance.cp9_checkpointVerified == true
  msg := "CP9 model integrity/provenance checkpoint not verified"
}

deny contains msg if {
  input.lifecycleControlGates.cp7_adversarialAndRedTeamGate.unreadableArtifactsDetected == true
  msg := "Unreadable or obfuscated model artifact detected"
}
```

```bash
# Run Rego unit tests and evaluate an Evidence Pack JSON or K8s inference YAML
conftest verify --policy ./policies
conftest test --policy ./policies schemas/examples/evidence-pack.example.json
conftest test --policy ./policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
```

决策行为：任何 `deny` 均应阻断或升级处理发布决策。证据：`OPA/Conftest` 决策日志。

### L6 — 运行时护栏：NeMo Guardrails

目的：针对 LLM 应用（输入 / 检索 / 对话 / 执行 / 输出护栏）的可编程**运行时（runtime）**控制——而非 CI 扫描器。上游项目：[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)；文档：[NeMo Guardrails 开发者指南](https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/overview)。

**切勿混淆以下三个名称：**

| 名称 | 它是什么 | 在本指南中的角色 |
| --- | --- | --- |
| `NeMo Guardrails` | 开源**护栏引擎（rails engine）**（Colang + `config.yml`、Python SDK / FastAPI 服务器） | 用于可编程网关式护栏的主要 L6 模式 |
| Meta `Llama Guard` | **内容审核模型（Moderation model）**（例如 LlamaGuard-7B / 后续 Llama Guard 版本） | 内容策略分类器；通常作为 NeMo 的输入/输出护栏接入 |
| Guardrails Hub `LlamaGuard7B` | Hub **校验器（validator）**封装（[guardrails-ai/llamaguard-7b](https://github.com/guardrails-ai/llamaguard-7b)；仓库已归档——请改用 Hub monorepo / `guardrails-ai-llamaguard-7b`） | 应用代码中可选的 L0 字符串校验；属于远程推理 Hub 依赖——不可替代 NeMo 护栏或意图门禁（Intent Gate） |

NeMo 已内置 **`llama guard check input` / `llama guard check output`** 接口，用于调用 `type: llama_guard` 模型（[Llama-Guard 集成](https://docs.nvidia.com/nemo/guardrails/configure-guardrails/guardrail-catalog/third-party/llama-guard)）。当您已在运行 NeMo 时，请优先采用该路径，而非单独安装仅限 Hub 的方案。

```bash
pip install nemoguardrails

```

```yaml
# config.yml (illustrative — pin models/endpoints in your environment)
models:
  - type: main
    engine: openai
    model: gpt-4o-mini
  - type: llama_guard
    engine: openai
    model: meta-llama/LlamaGuard-7b
    parameters:
      base_url: "http://llamaguard:8000/v1"
      api_key: EMPTY

rails:
  input:
    flows:
      - llama guard check input
      - jailbreak detection heuristics
  output:
    flows:
      - llama guard check output
      - self check output

```

运行时行为：护栏运行于**生产 / 预发布（staging）环境**，不能替代构建阶段的 CP7。阻断/放行及策略违规遥测数据必须发送至 `SIEM`（第 10 章）。CP7 红队演练工具（`Garak`、`Promptfoo`、`DeepTeam`）应针对**已启用护栏的**预发布端点进行测试——而非绕过护栏直接测试背后的原始模型。替代/补充方案：内部网关、`Lakera Guard`、Patronus；Hub 校验器仅作为辅助性 L0 检查（[护栏局限性](07-llm-rag-security.md#护栏的局限性)）。

### L2 — MLOps 基础设施与 Agent 测试

目的：除模型与 LLM 本身外，`MLOps` 基础设施及 Agent 逻辑也必须接受测试（第 5 章）。

```bash
# AI-exploits (Protect AI): known exploits against MLOps systems such as MLflow/Ray
git clone https://github.com/protectai/ai-exploits && cd ai-exploits
# AI-Infra-Guard (Tencent): discover security risks in AI infrastructure
# Agentic Security: red team for agents and tool misuse
pip install agentic_security

```

行为要求：这类测试通常在预发布环境中按季度或重大发布前运行，而不必每次构建都执行。严重发现必须中止发布。

### L2 — 模型隐私审计

目的：在发布基于敏感数据训练的模型之前，衡量 `Membership Inference`（成员推理）与 `Model Inversion`（模型反演）风险（第 4 章）。

```bash
# PrivacyRaven (Trail of Bits): black-box privacy leakage test
pip install privacyraven
# ML Privacy Meter: quantitative leakage risk assessment
pip install ml-privacy-meter

```

决策行为：如果成员推理成功率超出威胁模型阈值，应对模型使用 `DP-SGD` 重新训练、进行加固，或升级提交风险接受审批。证据：隐私风险报告。

### 汇总表：工具、命令与决策行为

| 工具 | 控制点 / 领域 | 代表性命令 | 决策标准 |
| --- | --- | --- | --- |
| `ModelScan`（+ [`ai_security_scan.py`](../scripts/README.zh.md) 示例） | 2 加载（Load） | `modelscan -p model.pkl -r json` / `ai_security_scan.py --model ./models/` | 发现不安全序列化或二进制文件头问题 |
| `Gitleaks` | 3 扫描（Scan） | `gitleaks detect --exit-code 1` | 发现任何密钥 |
| `Trivy` | 3 扫描（Scan） | `trivy fs --exit-code 1 --severity CRITICAL` | 存在严重（Critical）CVE |
| `lintML` / `NB Defense` | 3 扫描（Scan） | `lintml ./src` / `nbdefense scan` | 发现不安全模式/密钥 |
| `ART` | 7 测试（Test） | Python 脚本 + 断言 ASR | `ASR > baseline+δ` |
| `Garak` | 7 测试（Test） | `garak --probes promptinject ...` | 绕过率过高 |
| `Promptfoo` | 7 测试（Test） | `promptfoo redteam run` | critical bypass > 0 |
| `Syft` | 2, 9 | `syft dir:. -o cyclonedx-json` | —（证据生成） |
| `cdxgen aibom` | 2, 9 | `aibom .` | —（证据生成；通过 `Conftest/OPA` 强制检查完整性） |
| `model-signing` | 9 签名（Sign） | `model_signing sign/verify` | 验证失败 |
| `Conftest/OPA` | 4, 8 决策（Decision） | `conftest test evidence.json` | 出现任何 `deny` |
| `mcps-audit` *（Emerging）* | 3 扫描（MCP 仓库） | `mcps-audit ./mcp-server --json` | 严重 MCP 发现（能力要求：静态扫描报告） |
| `mcp-scan`（Snyk Agent Scan）*（Mature）* | 工作站 / SOC 安全卫生 | `uvx snyk-agent-scan@latest --json` | 影子 MCP / 工具投毒（非 CI 门禁） |
| `MCP-Shield` *（Emerging）* | 工作站 / SOC 安全卫生 | 参见工具文档 | 工具投毒 / 外泄通道 |
| `NeMo Guardrails`（+ `Llama Guard` 护栏） | 运行时（CP10） | `config.yml` 护栏 / `nemoguardrails` 服务 | 不作为 CI 门禁；阻断/放行 + 策略指标 → SIEM |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF：Sigstore model-signing；SLSA 溯源主题
- OWASP LLM Top 10 (2025)：`LLM01`、`LLM03`
- OWASP MCP Top 10：MCP 服务器扫描主题
- EU AI Act：第 11 条技术文档（与 AI-BOM 相邻）

**实施指南（本指南）**
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）

**运维与范围说明**
- *CLI 示例与退出码决策表属于实现模式；请在您的环境中验证工具版本与输出*

## OWASP ML Top 10 与 MLOps 阶段的映射

该表对于经典模型与 `MLOps` 生命周期尤为重要。请注意，`OWASP ML Top 10` 目前仍处于草案阶段，标识符可能会发生变更：

| `MLOps` 阶段 | 相关威胁 |
| --- | --- |
| `Planning and Design`（规划与设计） | 所有威胁，因为薄弱的设计会将风险扩散至整个生命周期 |
| `Data Engineering`（数据工程） | `ML02 Poisoning`、`ML06 Supply Chain`、`ML08 Skewing` |
| `Experimentation`（实验） | `ML06`、`ML07 Transfer Learning`、`ML10 Model Poisoning` |
| `Pipeline Dev & Test`（流水线开发与测试） | `ML02`、`ML06`、`ML10` |
| `CI / CD` | `ML06 Supply Chain` |
| `Continuous Training`（持续训练） | `ML02`、`ML06`、`ML08`、`ML10` |
| `Model Serving`（模型服务） | `ML01 Input Manipulation`、`ML03 Inversion`、`ML04 Membership`、`ML05 Theft`、`ML09 Output Integrity` |
| `Continuous Monitoring`（持续监控） | `ML01`、`ML02`、`ML08 Skewing`、`ML09` |

### 参考资料 / 来源映射

**框架与标准**
- OWASP ML Top 10（草案）：上表中的威胁 ID — 标识符可能会发生变更
- OpenSSF MLSecOps 白皮书 (2025)：MLOps 生命周期阶段对齐

**实施指南（本指南）**
- [OpenSSF MLSecOps 映射](11-governance-evidence.md#openssf-mlsecops-映射2025-年白皮书)（第 11 章）
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）

## 威胁、控制与工具参考卡

该参考卡的合并完整版本（包含 `Phase` 列及更多细节）位于**第 15 章附录 A**。为避免重复，请查阅该附录以获取将威胁映射至工具和生命周期阶段的完整表格。

### 参考资料 / 来源映射

**框架与标准**
- OWASP AI Exchange：[AI 安全矩阵](https://owaspai.org/go/aisecuritymatrix/)
- MITRE ATLAS：完整技术映射见[附录 B](15-conclusion-appendix.md#附录-bmitre-atlas-映射)（第 15 章）

**实施指南（本指南）**
- [附录 A - 威胁、控制与工具参考卡](15-conclusion-appendix.md#附录-a威胁控制措施与工具参考卡)（第 15 章）

## MITRE ATLAS 映射

> 本表为本指南的权威 ATLAS 映射；第 10 章中的 SOC 子集与第 15 章附录 B 均衍生自此表。

| 威胁 | 技术（Technique） | ID |
| --- | --- | --- |
| `Prompt Injection`（提示词注入） | `LLM Prompt Injection` | `AML.T0051` |
| `Jailbreak`（越狱） | `LLM Jailbreak` | `AML.T0054` |
| `Data Poisoning`（数据投毒） | `Poison Training Data` | `AML.T0020` |
| `Model Extraction`（模型窃取） | `Exfiltration via AI Inference API` | `AML.T0024` |
| `Adversarial Evasion`（对抗规避） | `Evade AI Model` | `AML.T0015` |
| `Supply Chain`（供应链） | `Publish Poisoned Models` | `AML.T0058` |
| `RAG Poisoning`（RAG 投毒） | `RAG Poisoning` | `AML.T0070` |
| `Retrieval Content Crafting`（检索内容伪造） | `Retrieval Content Crafting` | `AML.T0066` |
| `Memory Poisoning`（记忆投毒） | `AI Agent Context Poisoning` | `AML.T0080` |
| `Tool Abuse`（工具滥用） | `AI Agent Tool Invocation` | `AML.T0053` |
| `AI Reconnaissance`（AI 侦察） | `Discover AI Agent Configuration` | `AML.T0084` |
| `LLM Data Leakage`（LLM 数据泄露） | `LLM Data Leakage` | `AML.T0057` |
| `Agent-tool Exfiltration`（Agent 工具外泄） | `Exfiltration via AI Agent Tool Invocation` | `AML.T0086` |
| AI 蠕虫传播（AI Worm Propagation）*（emerging）* | 最接近的 ATLAS 技术：`AML.T0061`（LLM Prompt Self-Replication）；相关技术：`AML.T0070`（RAG Poisoning）、`AML.T0080`（context poisoning）；优先加固摄取与 Agent 边界 | - |
| 模型资源滥用（Model Resource Abuse） | `Cost Harvesting` | `AML.T0034` |

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：上表中的技术 — https://atlas.mitre.org/ （机器可读数据：https://github.com/mitre-atlas/atlas-data ）
- OWASP LLM Top 10 (2025)：交叉映射见[附录 B](15-conclusion-appendix.md#附录-bmitre-atlas-映射)（第 15 章）

## 商业工具市场图谱

除开源工具外，商业 `MLSecOps` 生态也在不断发展。下表旨在介绍用于“自研 vs 采购（build-vs-buy）”决策的**工具类别**，而非为特定产品背书或推广；具体选型应基于下一节的“工具选择标准”：

| 类别 | 市场代表厂商示例 | 使用场景 |
| --- | --- | --- |
| 综合 AI 安全平台 | `HiddenLayer`；`Protect AI`（Palo Alto Networks / Prisma AIRS, 2025）；`Robust Intelligence`（Cisco, 2024） | 模型扫描、威胁检测、审计 |
| 护栏 / 运行时 LLM 防护 | `Lakera`、`Prompt Security`、`CalypsoAI`、`Lasso Security` | 生产环境提示词/输出过滤 |
| AI 治理与合规 | `Credo AI`、`Cranium` | 治理、策略与合规文档管理 |
| 专项红队演练 | `Adversa`、`Mindgard` | 模型与 Agent 对抗测试 |
| 隐私与合成数据 | `Private AI`、`Nightfall`、`Gretel`、`Tonic`、`Skyflow` | PII 脱敏、DLP 与合成数据 |
| 安全联邦学习 | `Mithril Security`、`DynamoFL`、`Devron` | 隐私保护分布式训练 |

注：提及某一产品并不构成推荐。自本指南发布以来，厂商归属与产品集成情况可能已发生变化；采购前请核实当前状态。在选型时，应先识别威胁与控制措施，再依据以下标准评估开源与商业方案。

### 参考资料 / 来源映射

**框架与标准**
- NIST AI RMF：Govern（自研 vs 采购与供应商评估）
- ISO/IEC 42001：供应商与第三方 AI 服务主题

**实施指南（本指南）**
- [工具选择标准](#工具选择标准)
- [主要映射](#主要映射)

**运维与范围说明**
- *商业厂商名称仅为类别示例——不构成背书*

## 工具选择标准

一款合适的工具应具备以下多项特征：

* 能够与现有 `CI/CD` 集成。
* 为 `Evidence Pack` 提供结构化输出。
* 能够为发布决策生成明确的通过/失败/豁免（pass/fail/exception）信号。
* 可版本化且可审计。
* 与组织策略保持一致。
* 不需要长期依赖人工豁免。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书 (2025)：工具集成与供应链安全主题
- ISO/IEC 42001：运行策划和控制（将工具作为控制措施的实现载体）
- NIST AI RMF：Measure（产出证据的控制措施）

**实施指南（本指南）**
- [Evidence Pack](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）
- [反模式 - 用工具替代控制](09-anti-patterns.md#常见反模式)（第 9 章）

## 新兴 AI 原生威胁

现代 MLSecOps 必须考虑超越传统 ML 攻击的威胁。AI 原生威胁引入了自主行为，攻击者可利用 AI 系统发现目标、生成攻击策略、在互联环境中横向移动并滥用 AI 基础设施。

因此，未来的 MLSecOps 体系必须包含：

* Agent 行为安全
* 运行时自主性控制
* AI 工作负载监控
* 传播检测
* 自适应红队演练

安全验证不仅必须评估模型本身是否准确或安全，还必须评估整个 AI 系统能否抵御自主攻击行为。

### 参考资料 / 来源映射

**框架与标准**
- AI 蠕虫与自主传播主题 — 新兴 / 尚未标准化；参见[第 3 章 - 新兴威胁](03-threat-landscape.md#新兴与研究阶段威胁-汇总)

**实施指南（本指南）**
- [Agent 安全](08-agentic-ai-security.md)（第 8 章）

## 实践原则

工具应当使安全控制措施可落地执行，而不是取代安全思考。请先识别威胁与控制措施，再选择工具。

### 参考资料 / 来源映射

**实施指南（本指南）**
- [工具选择标准](#工具选择标准)
- [反模式](09-anti-patterns.md)（第 9 章）

**运维与范围说明**
- *本章中的商业工具名称仅为类别示例——不构成背书*
