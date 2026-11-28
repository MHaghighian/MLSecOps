# Kubernetes 推理工作负载策略（OPA / Conftest）

跨 `Pod`、`Deployment`、`StatefulSet`、`DaemonSet`、`Job`、`CronJob` 与 `Service` 实现**第 3、5、16 章**及**附录 E.7.3** 控制措施的可执行 Kubernetes 准入示例。

使用 `package mlsecops.k8s`，以确保在 Conftest 递归加载 `policies/` 时，证据包检查（运行 `package main` 的 `conftest test --policy policies ...`）与 Kubernetes 清单检查互不冲突。

- 策略：[`inference_workload.rego`](../k8s/inference_workload.rego) · 单元测试：[`inference_workload_test.rego`](../k8s/inference_workload_test.rego)
- 夹具：[`testdata/inference-pass.yaml`](../k8s/testdata/inference-pass.yaml) · [`testdata/inference-fail.yaml`](../k8s/testdata/inference-fail.yaml)

## 强制执行的控制措施

| 领域 | 强制执行的规则（`deny`） |
|---|---|
| **不可变镜像（`CP 9`）** | 所有 `containers` 和 `initContainers` 必须使用 `@sha256:<64-hex>` 固定镜像（拒绝 `:latest` 与可变标签） |
| **模型加载与密钥卫生（`Ch.5/16`）** | 禁用 `--trust-remote-code` CLI 参数及 `TRUST_REMOTE_CODE`/`HF_HUB_TRUST_REMOTE_CODE` 环境变量；拒绝根目录/系统目录的 `--allowed-local-media-path`（`/`、`/etc`、`/root`、`/var`、`/home`）LFI 攻击向量；拦截内联环境变量密钥（`HF_TOKEN`、`VLLM_API_KEY`、`OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`AWS_SECRET_ACCESS_KEY`、`*_TOKEN`/`*_SECRET`/`*_API_KEY`/`*_PASSWORD`）及硬编码的 CLI 令牌字面量（`sk-`、`hf_`、`ghp_`、`glpat-`、`xox*-`、`AKIA`/`ASIA`） |
| **推理认证与暴露面（`Ch.16`）** | 要求在 `vllm` 容器上配置非空的 `VLLM_API_KEY`（通过 `valueFrom` 或非空值）或 `--api-key`；拒绝 `hostNetwork`、`hostPID`、`hostIPC`、`hostPath` 卷、`ports[].hostPort` 以及 `Service` `LoadBalancer`/`NodePort` 或 `spec.externalIPs`（`CVE-2020-8554`） |
| **受限 Pod 安全标准（Restricted PSS）** | 拒绝 `privileged: true` 与 `procMount: Unmasked`；强制要求 `allowPrivilegeEscalation: false`、Pod 与容器级的非 root `runAsNonRoot: true` / UID `!= 0`（拦截容器覆盖设置及继承的 Pod `runAsUser: 0`）、`seccompProfile` `RuntimeDefault`/`Localhost`、`capabilities.drop: ["ALL"]`（除可选的 `NET_BIND_SERVICE` 外不得添加额外权能）以及 `readOnlyRootFilesystem: true` |
| **计算资源与 SA 令牌限制（`Ch.3/16`）** | 要求在推理容器上配置 `resources.limits.memory` 与 `automountServiceAccountToken: false` |

## 本地运行

```bash
conftest verify --policy policies
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-fail.yaml
```

请参阅[第 16 章 — Kubernetes 部署参考](../../chapters-zh/16-kubernetes-deployment-reference.md)与 [policies README](./README.md)。
