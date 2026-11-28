# 策略即代码（Policy-as-Code）示例（OPA / Conftest）

实现第 3、4、5、6、7、8、10、12 与 16 章所述控制措施的可执行示例。

| 文件 | 用途 |
|---|---|
| [`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) | 证据包准入策略（`package main`），强制执行阻断门禁（`CP4`/`CP7`/`CP8`、量化的 `agentMisalignmentScore <= 0.15` 与 `redTeamPhasesCompleted >= 4`）、`CP8↔CP9` SHA-256 摘要绑定、CycloneDX 组件 SHA-256 验证与弱哈希拒绝（`MD5`/`SHA-1`）、`aisbom:unreadable`、`dataProvenance` PII 与备份吊销、`localRunnerConfig`（`E.1.7`）、`runtimeTelemetry.rawPromptLoggingDisabled`、`MCP09` 哈希固定/漂移/同名仿冒/明文传输/SSRF、OWASP `ASI02`/`ASI03`/`ASI06`/`ASI07`/`ASI08`（`delegationDepthMax <= 4`）、受限的 MCP 采样以及 KV 缓存隔离 |
| [`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego) | 覆盖允许/拒绝与故障关闭（fail-closed）边界情况的非冗余 Rego 单元测试（`conftest verify`） |
| [`k8s/`](./k8s-README.md) | Kubernetes 推理工作负载与 `Service` 加固（`package mlsecops.k8s` — 摘要固定 `@sha256:` 镜像、`--trust-remote-code` / 高危 `--allowed-local-media-path`、内联环境变量与 CLI 密钥、`vLLM` 认证、`host*`/`hostPort`/`LoadBalancer`/`NodePort`/`externalIPs`、`restricted` PSS `runAsNonRoot` + `seccompProfile` + 非 `Unmasked` `procMount` + `capabilities.drop: ["ALL"]` + `readOnlyRootFilesystem` + `resources.limits.memory` + `automountServiceAccountToken: false`） |
| [`witness/`](./witness-README.md) | **Witness**（`in-toto/witness`）与 **Archivista**（`in-toto/archivista`）步骤收集策略（`mlsecops-witness-policy.json`，含 Base64 编码的 OPA Rego 模块，用于检查干净的 `git` 工作区与 `command-run` 零退出码） |
| [`testdata/`](../testdata/evidence-pack.fail-digest.json) | 负向证据包测试夹具（[`evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json)、[`evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)） |

## 本地运行

```bash
# Run all Rego unit tests across policies/ and policies/k8s/
conftest verify --policy policies

# Evaluate Evidence Packs
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
conftest test --policy policies policies/testdata/evidence-pack.fail-unpinned-mcp.json

# Evaluate Kubernetes inference manifests
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-fail.yaml

# Companion static scanner (MCP manifests/pins + header-first Pickle/ZIP/Safetensors/GGUF/ONNX/NumPy checks)
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/weights/
```

> `cp8_cp9_admission.rego` 使用 Conftest 默认的 `package main`，因此 `conftest test --policy policies ...` 无需额外的命名空间参数即可评估规则；而 `policies/k8s/` 使用 `package mlsecops.k8s`，以确保证据包检查与 Kubernetes 清单检查互不冲突。

在晋级制品前将证据包检查接入 CI，并搭配 Kubernetes 清单/集群准入控制（Kyverno/`policies/k8s/`、OPA Gatekeeper 或部署流水线中的 Conftest），使 **CP 9** 成为**硬性存储/部署门禁**；有关规则 ID 与 CLI 选项，请参阅[配套脚本 README](../../scripts/README.zh.md)。

这些策略为**参考示例**。请根据您的证据包生成方调整阈值与字段名称。
