# 第 16 章：Kubernetes 部署参考

## 目的

本章提供在 Kubernetes 上部署与加固 ML/LLM 推理的**运维参考模式**。它通过集群层面的具体控制措施，补充了[第 7 章](07-llm-rag-security.md)中的多租户控制与[第 6 章](06-pipeline.md)中的生命周期决策点。

> **适用范围：** 云原生企业级推理（vLLM、KServe、Triton、Ray Serve、自定义网关）。边缘/物联网（Edge/IoT）与机密 GPU（TEE）模式不在本章讨论范围内——请参阅厂商文档及专用框架。

> **无捆绑集群清单：** 下文的 Kubernetes 部署模式属于架构性指南（不包含捆绑的集群 YAML 或 Helm Chart）。请使用持续维护的上游参考（vLLM production-stack、Kyverno 策略示例、KServe 文档）在您的环境中实施并**测试**基础设施即代码（IaC）。配套的机器可读证据包（`Evidence Pack`）JSON Schema 位于 [`schemas/`](../schemas/zh/README.md)，可执行的 `OPA/Conftest` 准入示例位于 [`policies/`](../policies/zh/README.md)（包括位于 [`policies/k8s/`](../policies/zh/k8s-README.md) 的 Kubernetes 工作负载加固策略）。

### 参考资料 / 来源映射

**框架与标准**
- Kubernetes Pod 安全性标准（Pod Security Standards）；CNCF 安全技术咨询组（Security TAG）指南
- OWASP LLM Top 10：部署与供应链主题（`LLM03`、`LLM05`）

**实施指南（本指南）**
- [云原生与多租户部署](07-llm-rag-security.md#云原生与多租户部署)（第 7 章）
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）

**运维与范围说明**
- *命名空间布局与 Kyverno 策略名称均为示例性模式——请根据您的集群基线进行验证*

## 参考架构

```mermaid
flowchart TB
    User[Client / Agent] --> GW[AI Gateway namespace]
    GW --> Inf[ai-inference namespace]
    Inf --> Reg[Signed model registry]
    Kyverno[Kyverno admission] -.-> Inf
    NP[NetworkPolicy default-deny] -.-> Inf
    SOC[SIEM / runtime monitor] --> Inf
    GW --> SOC
```

![](../assets/diagrams/16-kubernetes-deployment-reference_01.png)

*图 - Kubernetes 上 ML/LLM 推理的分层参考架构，将边缘、命名空间、准入、网络、工作负载、运行时与供应链层映射到各自的安全目标与控制措施。*

| 层级 | 安全目标 | 示例控制措施 |
|---|---|---|
| 边缘层（Edge） | 身份认证（AuthN）、速率限制、提示词策略 | AI 网关（第 7 章） |
| 命名空间层（Namespace） | 爆炸半径隔离 | 分离 `ai-inference`、`ai-gateway`、`ai-training` |
| 准入层（Admission） | 拦截未签名镜像 | Kyverno `verifyImages` / `ImageValidatingPolicy` |
| 网络层（Network） | 减少横向移动 | 默认拒绝（Default-deny）+ 显式出站允许列表 |
| 工作负载层（Workload） | 最小权限 | 受限级（Restricted）PSA、非 root 运行、移除能力（dropped caps）、GPU 节点池 |
| 运行时层（Runtime） | 攻击检测 | 针对 GPU 滥用与加密挖矿的 Falco/Tetragon 规则 |
| 供应链层（Supply chain） | 模型完整性 | 部署时执行 Cosign 验证 + 摘要固定（digest-pinned）镜像 |

### 参考资料 / 来源映射

**框架与标准**
- Kubernetes Pod 安全性标准；CNCF 安全 TAG —— 分层防御模型

**实施指南（本指南）**
- [目的](#目的)（本章）
- [云原生与多租户部署](07-llm-rag-security.md#云原生与多租户部署)（第 7 章）

## 先决条件

| 要求 | 说明 |
|---|---|
| Kubernetes 1.25+ | 需要支持 NetworkPolicy |
| 支持策略强制执行的 CNI | Calico、Cilium 或同等组件 |
| 策略引擎 | Kyverno 或 OPA Gatekeeper |
| 已签名镜像 | 集群中已配置 Cosign/Sigstore 密钥 |
| GPU Operator（如适用） | NVIDIA GPU Operator 或云托管 GPU 节点 |

### 参考资料 / 来源映射

**框架与标准**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)（1.25+ 基线）

**实施指南（本指南）**
- [参考架构](#参考架构)（本章）

**运维与范围说明**
- *版本与 CNI 要求均为最低门槛——请根据平台团队的集群标准进行验证*

## 命名空间隔离与 RBAC

将**训练**、**推理**、**网关**和**可观测性**视为独立的信任域。生产环境推理命名空间应当：

- 使用 Pod 安全性准入（Pod Security Admission）`restricted` 级别（或贵组织的等效标准）。
- 在专用的 ServiceAccount 下运行工作负载，且**不绑定**任何 `cluster-admin` 权限。
- 禁用 `automountServiceAccountToken`，除非边车容器（sidecar）确实需要访问 Kubernetes API。
- 使用不同的镜像仓库路径和签名密钥隔离**预发布（staging）**与**生产（production）**命名空间。

**上游参考：** [Kubernetes Pod 安全性标准](https://kubernetes.io/docs/concepts/security/pod-security-standards/)、[Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)。

| 反模式 | 正确替代方案 |
|---|---|
| 所有 ML 工作负载共用单个 `default` 命名空间 | 按生命周期阶段划分专用命名空间 |
| 具备密钥写入权限的推理 ServiceAccount | 只读 ServiceAccount；通过 External Secrets Operator 获取密钥 |
| 为数据科学家共享 `cluster-admin` 权限 | 命名空间作用域的 RBAC + 紧急破窗（break-glass）审计 |

### 参考资料 / 来源映射

**框架与标准**
- [Kubernetes Pod 安全性标准](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)

**实施指南（本指南）**
- [云原生与多租户部署](07-llm-rag-security.md#云原生与多租户部署)（第 7 章）

## 网络策略——默认拒绝

AI 推理 Pod 不应拥有无限制的出站流量权限。尤其是智能体（Agentic）工作负载，在运行时可能会调用不可预测的外部 API；与其假装在部署时就能预知每一个目标地址，不如采用**可见性 + 允许列表**（[Application Security Standards 关于 AI 出站流量的实战手册](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)）。

推荐模式：

1. 对推理命名空间中的所有入站与出站流量实施**默认拒绝（Default-deny）**。
2. **仅允许**来自 AI 网关命名空间/Pod 标签的入站流量。
3. 显式允许出站至：DNS、内部向量数据库、可观测性收集器以及经批准的外部 API（如有条件，通过出站网关转发）。
4. 在网关或出站代理处记录出站请求日志，用于 SOC 关联分析（第 10 章）。

**上游参考：** [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)、[Cilium 网络策略指南](https://docs.cilium.io/en/stable/security/policy/)。

对于服务网格（service mesh）部署，可按照第 7 章多租户表格中的说明，使用 **Istio/Linkerd 授权策略**（mTLS + L7 规则）补充 NetworkPolicy。

### 参考资料 / 来源映射

**框架与标准**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Cilium 网络策略指南](https://docs.cilium.io/en/stable/security/policy/)
- [Application Security Standards - AI 出站流量实战手册](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**实施指南（本指南）**
- [高级多租户加固](07-llm-rag-security.md#高级多租户加固)（第 7 章）
- [SOC 集成](10-monitoring-soc-ir.md#soc-集成)（第 10 章）

## 准入控制——验证已签名镜像

未经签名或被篡改的容器/模型镜像严禁调度到生产推理命名空间中。请将此控制措施与**控制点 9（完整性与溯源，Integrity and Provenance）**及镜像仓库晋升策略对齐（第 5 章）。

Kyverno 可在准入阶段强制验证 Cosign 签名。OWASP/OpenSSF 供应链实践对应于：

- **签名验证** —— 使用组织密钥或无密钥 GitHub OIDC 签名的镜像
- **可选证明（Attestations）** —— SLSA 溯源信息、SBOM（CycloneDX）、自定义模型溯源类型

**上游参考：** [Kyverno verifyImages (Sigstore/Cosign)](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/sigstore/)、[Kyverno 策略库 — verify-image](https://artifacthub.io/packages/kyverno/kyverno-policies/verify-image)。

对于 Kyverno 1.18+，建议迁移至 [`ImageValidatingPolicy`](https://kyverno.io/docs/policy-types/image-validating-policy/)，以获得更清晰的审计报告及具名验证阶段（签名 → 证明 → 摘要变更）。

**准入行为：** Pod 创建 → 验证失败 → **拒绝（Deny）**。将拒绝事件记录在 `Evidence Pack` 的 `policy` 部分。

**绑定 CP 8 → CP 9：** 如果与发布时批准的摘要不同的镜像仍可被调度，那么仅做签名验证是不够的。应将 `Evidence Pack`（或仓库证明）传入准入控制器/Conftest，使 `modelArtifact.sha256Digest` 等于 `lifecycleControlGates.cp8_releaseDecisionGate.boundToCp9Digest` —— 参见[第 6 章绑定机制](06-pipeline.md#将-cp-8-绑定至-cp-9消除-toctou-间隙)与 [`policies/cp8_cp9_admission`](../policies/zh/cp8_cp9_admission.md)。

**KV 与模型存储：** 保持租户 KV 分区隔离（[第 7 章](07-llm-rag-security.md#kv-cache-安全)）；在未记录风险接受的情况下，切勿在共享 GPU 节点上启用跨模型 KV 复用。对于磁盘上的高保障权重存储，除仓库签名外，还可评估机密虚拟机（confidential-VM）/加密卷模式（新兴 CVM 风格存储）—— 同时仍需强制实施 Seccomp/AppArmor，并修补可导致容器逃逸至 GPU 宿主机的节点本地提权（LPE）类漏洞。

### 参考资料 / 来源映射

**框架与标准**
- [Kyverno verifyImages (Sigstore/Cosign)](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/sigstore/)
- [Kyverno ImageValidatingPolicy](https://kyverno.io/docs/policy-types/image-validating-policy/)
- OpenSSF SLSA / Sigstore 供应链实践

**实施指南（本指南）**
- [溯源与签名](05-model-artifact-supply-chain.md#溯源与签名)（第 5 章）
- [生命周期控制点 9](06-pipeline.md#生命周期控制点)（第 6 章）
- [`policies/`](../policies/zh/README.md)

## Docker Model Runner 与集群服务对比

**Docker Model Runner（DMR）** 是一种面向开发者/CI 的方式，用于在工作站或 Compose 栈上拉取 OCI 打包的模型并提供 OpenAI 兼容的 API（[文档](https://docs.docker.com/ai/model-runner/)）。在受支持的 NVIDIA 宿主机上，它甚至可以使用 **vLLM 作为引擎**。但这**并不**意味着 DMR 可以替代本章所述的集群模式：

| 关注点 | DMR / 笔记本-CI | 本章（K8s） |
|---|---|---|
| 推理 API 身份认证 | 默认通常无认证 | 按设计启用 API 密钥 / 网关 / mTLS |
| 准入 / 摘要绑定 | 手动 / CI 策略 | Kyverno/OPA + CP 9 |
| 多租户 KV / NetworkPolicy | 不在范围之内 | 共享 GPU 层级必需 |
| 晋升路径 | 打包至组织仓库，随后进入 K8s 控制流程 | 准入时验证；故障关闭（fail closed） |

在适用场景下按[附录 E.1.7](17-appendix-e-implementation-reference.md#e17-开发者本地推理docker-model-runner) 使用 DMR；生产推理则保持遵循下文的控制措施（打包方式参见[第 5 章 OCI 工件](05-model-artifact-supply-chain.md#作为-oci-制品的模型分发层)）。

## Kubernetes 上的 vLLM —— 安全部署模式

[vLLM production-stack](https://github.com/vllm-project/production-stack) 项目记录了带 API 密钥保护的 Helm 部署方式：

| 控制措施 | 实现方式 |
|---|---|
| API 身份认证 | Helm values 中的 `vllmApiKey` → 环境变量 `VLLM_API_KEY`；路由器校验 Bearer 令牌 |
| 多租户密钥 | vLLM 原生支持逗号分隔的密钥列表；production-stack 路由器强制执行允许列表（[PR #937](https://github.com/vllm-project/production-stack/pull/937)） |
| HF 模型访问 | 从 Kubernetes Secret 读取 `HF_TOKEN`，而非在 git 中硬编码明文值 |
| 健康检查 | 用于存活（liveness）/就绪（readiness）探针的 `/health` 端点 |

参考教程：`production-stack/tutorials/11-secure-vllm-serve.md`

```yaml
# Minimal pattern (adapt from production-stack values-11-secure-vllm.yaml)
servingEngineSpec:
  vllmApiKey:
    secretName: inference-api-key
    secretKey: VLLM_API_KEY
  modelSpec:
    - name: llama3
      repository: vllm/vllm-openai
      tag: latest   # Prefer digest pin in production: image@sha256:...
      modelURL: meta-llama/Llama-3.1-8B-Instruct
      requestGPU: 1
```

**vLLM 的 MLSecOps 检查清单（在示例策略 [`policies/k8s/inference_workload.rego`](../policies/zh/k8s-README.md) 中强制执行）：**

- [ ] 部署前已通过摘要固定镜像（`@sha256:...`）并完成 Cosign 验证；禁止 `--trust-remote-code` 以及指向 root/系统路径的 `--allowed-local-media-path`
- [ ] 每个租户或环境均配置非空的 `VLLM_API_KEY`（通过 `secretKeyRef` 注入，切勿使用明文环境变量/CLI 字面量）
- [ ] 不使用 `hostPort`、`hostNetwork`/`hostPID`/`hostIPC`/`hostPath`，且不绕过网关/WAF 直接暴露 `LoadBalancer`/`NodePort`/`externalIPs` 类型的 `Service`
- [ ] 容器与 `initContainers` 均遵循受限级（Restricted）PSS：`runAsNonRoot: true`、`runAsUser != 0`、`seccompProfile: RuntimeDefault`/`Localhost`、`procMount != Unmasked`、`capabilities.drop: ["ALL"]`、`readOnlyRootFilesystem: true`、`resources.limits.memory`、`automountServiceAccountToken: false`
- [ ] 针对 CVE 类问题已考虑 GPU 内存清理（参见第 13 章 LeftoverLocals）
- [ ] 路由器与引擎的 NetworkPolicy 限制了能够访问 8000 端口的来源

**上游参考：** [vLLM production-stack — 安全 vLLM 服务教程](https://github.com/vllm-project/production-stack/blob/main/tutorials/11-secure-vllm-serve.md) 及该教程中的 Helm values —— 请在您的集群中适配并测试。

### 参考资料 / 来源映射

**框架与标准**
- [vLLM production-stack](https://github.com/vllm-project/production-stack)
- [PR #937 - 多租户 API 密钥](https://github.com/vllm-project/production-stack/pull/937)

**实施指南（本指南）**
- [LeftoverLocals 案例研究](13-case-studies.md#leftoverlocalscve-2023-4969-已记录事件)（第 13 章）
- [GPU 隔离](#gpu-隔离与共享推理)（本章）

**运维与范围说明**
- *Helm 代码片段仅为示例——晋升前请固定镜像摘要并在非生产环境中测试*

## KServe 与通用模型服务

[KServe](https://github.com/kserve/kserve) 是常见的 Kubernetes 模型服务层。无论采用何种框架，MLSecOps 控制措施同样适用：

| 控制措施 | KServe / 通用应用 |
|---|---|
| 认证与授权（AuthN/Z） | Istio/Knative 授权、OAuth2 代理或外部 AI 网关 |
| 模型存储 | 已签名的 OCI 工件或已签名的 PVC 快照；在 `Predictor` 推出前执行验证 |
| 自动扩缩容 | 基于 GPU 工作负载的 HPA —— 监控**算力劫持**（第 3 章、第 10 章） |
| 金丝雀 / 影子发布 | KServe 金丝雀流量拆分 —— 与第 6 章持续训练（CT）周期控制对齐 |

切勿在没有网关护栏的情况下将 `InferenceService` 直接暴露到互联网。

### 参考资料 / 来源映射

**框架与标准**
- [KServe](https://github.com/kserve/kserve) 项目文档

**实施指南（本指南）**
- [重训模型的安全部署方法](06-pipeline.md#重训练模型的安全部署方法)（第 6 章）
- [AI 算力劫持](03-threat-landscape.md#ai-算力劫持-已证实-活跃模式)（第 3 章）

## GPU 隔离与共享推理

GPU 相关事件（LeftoverLocals `CVE-2023-4969`、被攻陷的 Ray/vLLM 集群上的加密挖矿）表明，对于敏感的多租户层级而言，**仅靠软件时间分片（time-slicing）是不够的**。

| 风险 | 控制措施 |
|---|---|
| 跨进程 GPU 内存泄漏 | 驱动更新、内存清理、进程隔离（第 13 章） |
| 租户间 `KV Cache` 泄漏 | 租户分区缓存；会话清理；禁止共享粘性缓存键；参见[第 7 章 KV Cache 安全](07-llm-rag-security.md#kv-cache-安全)（重构与前缀侧信道对比；`CAG` 持久化） |
| GPU 同机共置侧信道 | NVIDIA MIG 或按租户层级分配专用 GPU |
| 未经授权的 GPU 工作负载 | 节点污点（`nvidia.com/gpu`）、资源配额、针对异常 GPU 进程的 Falco 规则 |
| 加密挖矿 | 运行时监控 + GPU 利用率偏离预期推理基线的异常检测 |

推理安全可观测性应当捕获**服务行为信号**（处理程序基线、加速器使用异常），而不仅仅是模型质量指标（[ARMO 推理可观测性分析](https://www.armosec.io/blog/observability-for-ai-inference-servers/)）。

### 参考资料 / 来源映射

**框架与标准**
- [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969)（LeftoverLocals）；NVIDIA MIG 文档（厂商）

**实施指南（本指南）**
- [第 7 章 — KV Cache 安全](07-llm-rag-security.md#kv-cache-安全)
- [LeftoverLocals 案例研究](13-case-studies.md#leftoverlocalscve-2023-4969-已记录事件)（第 13 章）
- [安全指标](10-monitoring-soc-ir.md#安全指标)（第 10 章）

## 集群上的运行时安全

| 工具 | 在 MLSecOps 中的作用 |
|---|---|
| **Falco** | 检测推理 Pod 中的 Shell 生成、意外出站连接与加密挖矿程序 |
| **Tetragon/eBPF** | 细粒度的进程与网络可观测性 |
| **KubeArmor** | 针对 ML Pod 加固的强制执行与审计 |
| **Cilium Hubble** | 用于 NetworkPolicy 调试与威胁狩猎的流量可见性 |

在 SOC 剧本中将运行时告警映射到 `MITRE ATLAS` 技术（第 10 章）。

### 参考资料 / 来源映射

**框架与标准**
- MITRE ATLAS：运行时与基础设施技术（在 SOC 剧本中映射）；Falco、Tetragon/eBPF、KubeArmor、Cilium Hubble —— 上游项目文档

**实施指南（本指南）**
- [检测工程](10-monitoring-soc-ir.md#检测工程)（第 10 章）
- [使用 MITRE ATLAS 进行威胁分析](10-monitoring-soc-ir.md#使用-mitre-atlas-进行威胁分析)（第 10 章）

## 智能体工作负载的出站控制

当智能体运行在集群**内部**并动态生成出站流量时：

1. 部署**出站网关**（Envoy/Squid），配置域名允许列表与完整请求日志记录。
2. 禁止智能体执行器 Pod 直接访问互联网出站流量。
3. 添加新的出站目标前必须经过人工审批（`Intent Gate`，第 8 章）。
4. 在 SIEM 中将出站日志与提示词/工具遥测数据进行关联分析。

### 参考资料 / 来源映射

**框架与标准**
- [Application Security Standards - AI 出站流量实战手册](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**实施指南（本指南）**
- [Intent Gate](08-agentic-ai-security.md#intent-gate)（第 8 章）
- [遥测所需数据](10-monitoring-soc-ir.md#遥测所需数据)（第 10 章）

## Kubernetes 上的 MCP 服务器

当 MCP 工具服务器作为集群工作负载（边车容器或独立 Deployment）运行时，请采用与推理服务相同的隔离模型，并叠加[第 7 章](07-llm-rag-security.md#模型上下文协议mcp安全)中的 MCP 专属控制措施：

| 风险 | 控制措施 |
|---|---|
| 拥有 ClusterRole 的 MCP 服务器 | 专用命名空间；禁止 `cluster-admin`；RBAC 仅限所需 API |
| 未签名的 MCP 镜像 | Kyverno Cosign 验证（与推理服务相同） |
| 运行时工具 Schema 抽毯攻击（rug-pull） | 带哈希固定 `tools/list` 的边车 MCP 网关；将 Schema 变更记录至 SIEM |
| 影子 MCP 边车容器 | 准入阶段拒绝未注册的 MCP 容器名称；在 Kyverno 中维护允许列表 |
| 来自 MCP Pod 的出站流量 | 默认拒绝 NetworkPolicy；通过出站网关路由工具 HTTP 请求 |

部署前将集群清单与 MCP 服务器源码审查工具（如 `mcps-audit`）配合使用（第 12 章）。

### 参考资料 / 来源映射

**框架与标准**
- OWASP MCP Top 10：`MCP03`、`MCP09`

**实施指南（本指南）**
- [模型上下文协议（MCP）安全](07-llm-rag-security.md#模型上下文协议mcp安全)（第 7 章）
- [附录：参考性工具命令列表](12-threat-control-tools-map.md#附录参考性工具命令参考)（第 12 章）

## 映射到生命周期控制点

| 生命周期控制点 | Kubernetes 控制措施 |
|---|---|
| 3 — 安全与质量审查 | 扫描集群清单的 IaC；扫描推理镜像 |
| 8 — 发布决策 | 策略审查：NetworkPolicy + Kyverno + PSA 级别已记录在案 |
| 9 — 完整性与溯源 | 在适用情况下使用 Cosign 为镜像/模型工件签名；在准入阶段通过 Kyverno 验证 |
| 10 — 存储与监控 | 部署已签名摘要；启用向 SOC 上报运行时与 GPU 遥测数据 |

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）：部署/监控生命周期对齐

**实施指南（本指南）**
- [生命周期控制点](06-pipeline.md#生命周期控制点)（第 6 章）
- [什么是 Evidence Pack？](11-governance-evidence.md#什么是-evidence-pack)（第 11 章）

## 工具与参考索引

| 资源 | URL |
|---|---|
| vLLM production-stack | https://github.com/vllm-project/production-stack |
| KServe | https://github.com/kserve/kserve |
| Kyverno 镜像验证 | https://kyverno.io/docs/policy-types/image-validating-policy/ |
| awesome-MLSecOps（社区索引） | https://github.com/RiccardoBiosas/awesome-MLSecOps |
| OpenSSF 安全 MLOps 白皮书 | https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf |
| KubeStellar Console（多集群 MLSecOps 仪表板） | https://github.com/kubestellar/console |

### 参考资料 / 来源映射

**框架与标准**
- 表中的上游 URL（vLLM、KServe、Kyverno、OpenSSF 白皮书）

**实施指南（本指南）**
- [商业工具市场图谱](12-threat-control-tools-map.md#商业工具市场图谱)（第 12 章）以获取更广泛的工具背景

**运维与范围说明**
- *工具索引仅供参考——不构成背书；请结合您的威胁模型评估适用性*

## 最低基线检查清单（第 2 级生产环境）

- [ ] 采用受限级（restricted）PSA 的专用命名空间（`runAsNonRoot`、`seccompProfile`、`readOnlyRootFilesystem`、禁止 `host*`/`hostPort`/`procMount: Unmasked`）—— 通过 [`policies/k8s/`](../policies/zh/k8s-README.md) 进行验证
- [ ] 默认拒绝 NetworkPolicy + 仅限网关入站（禁止裸露的 `LoadBalancer`/`NodePort`/`externalIPs`）
- [ ] Kyverno（或 OPA）在生产命名空间中拦截未签名/未固定摘要（`@sha256:`）的镜像及 `--trust-remote-code`
- [ ] 推理 Pod：非 root 运行、移除 `ALL` 能力、`automountServiceAccountToken: false`、受限的 `resources.limits.memory`、通过 External Secrets/`secretKeyRef` 注入密钥
- [ ] vLLM/KServe 受非空 `VLLM_API_KEY` 或网关处的 OAuth 保护
- [ ] 已记录 GPU 隔离策略（针对敏感租户采用 MIG 或专用节点）
- [ ] 已启用针对 GPU 滥用与加密挖矿的运行时规则
- [ ] 仅部署与 `Evidence Pack` 关联的摘要固定且已签名镜像

### 参考资料 / 来源映射

**框架与标准**
- Kubernetes Pod 安全性标准；Kyverno Cosign 验证

**实施指南（本指南）**
- [第 2 级：运维化（Operational）](14-maturity-roadmap.md#第-2-级运营级)（第 14 章）
- 上方的[最低基线检查清单](#最低基线检查清单第-2-级生产环境)条目

## 实践原则

Kubernetes 保障模型运行**在哪里**（where）的安全；MLSecOps 保障**运行什么**（what）以及**是否**（whether）允许晋升的安全。缺乏生命周期完整性控制与发布决策的集群加固是不完整的——而将已签名模型部署在完全敞开的命名空间中同样不安全。

### 参考资料 / 来源映射

**框架与标准**
- OpenSSF MLSecOps 白皮书（2025）：基础设施与生命周期集成

**实施指南（本指南）**
- [发布决策模型](06-pipeline.md#发布决策模型)（第 6 章）
- [参考架构](#参考架构)（本章）

## 实践总结

1. 使用最小权限 RBAC 将推理隔离在专用命名空间中。
2. 默认拒绝网络流量；仅通过 AI 网关暴露推理服务。
3. 在生产命名空间的准入阶段强制执行 Cosign 验证。
4. 对于 vLLM，采用 production-stack 模式管理 API 密钥与 Secret —— 切勿将密钥提交到 git。
5. 将 GPU 内存与共享推理视为一级威胁（LeftoverLocals、KV Cache）。
6. 为每个晋升的工件将集群控制措施与 `Evidence Pack` 记录配对关联。

### 参考资料 / 来源映射

**实施指南（本指南）**
- [E.1.3 自托管 LLM 架构卡片](17-appendix-e-implementation-reference.md#e13-自托管-llmkubernetes-上的-vllmkserve)（第 17 章）；本章上述各节
- [附录 E.7.3 — 自托管模型平台实操示例](17-appendix-e-implementation-reference.md#e73-示例-c自托管模型平台kubernetes-上的-vllmkserve)（准入 + 服务 + KV/GPU 隔离）
