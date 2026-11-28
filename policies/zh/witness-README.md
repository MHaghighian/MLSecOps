# Witness 与 Archivista 策略示例（`policies/witness/`）

可执行的 **Witness**（`in-toto/witness`）策略模板与工作流，将 **in-toto 证明（Attestations）**、**DSSE 信封（Envelopes）**、**Witness 步骤集合（`https://witness.dev/attestations/collection/v0.1`）** 以及 **Archivista** 图溯源存储与 MLSecOps `CP 7 / CP 8 ↔ CP 9` 门禁串联起来。

- 模板文件：[`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json)
- 详细架构与协议参考：[`references/INTOTO-WITNESS-ARCHIVISTA.md`](../../references/zh/INTOTO-WITNESS-ARCHIVISTA.md)
- 配套 Schema：[`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json)

---

## 1. [`mlsecops-witness-policy.json`](../witness/mlsecops-witness-policy.json) 验证的内容

在 **Witness** 中，步骤策略在已签名的 `https://witness.dev/attestations/collection/v0.1` 信封内定义所需的证明者（attestor）URI，以及经过 **Base64 编码**的嵌入式 OPA Rego 模块（`regopolicies[].module`），当 `deny[msg]` 匹配时即故障关闭（fail closed）：

| 证明者类型 | 强制检查项 | 原理依据 |
|---|---|---|
| `https://witness.dev/attestations/git/v0.1` | 拒绝非空的 `input.status`（脏 git 工作区） | 防止未跟踪的本地补丁混入已发布的检查点 |
| `https://witness.dev/attestations/material/v0.1` | 记录步骤前输入文件的 SHA-256 摘要 | 将数据集/配置输入绑定到溯源图中 |
| `https://witness.dev/attestations/product/v0.1` | 记录步骤后输出文件的 SHA-256 摘要 | 绑定模型权重与证据包输出 |
| `https://witness.dev/attestations/command-run/v0.1` | 拒绝 `input.exitcode != 0`（`package commandrun`） | 证明 `CP 7` 评估 / `CP 9` 打包命令已成功执行且未被绕过 |

> **为什么 JSON 内的 Rego 采用 Base64 编码（并与 `policies/*.rego` 分开存放）：** Witness 策略 JSON 以 Base64 存储 `regopolicies[].module`，并评估使用 `deny[msg] { ... }`（`package commandrun` / `package git`）编写的 Rego 模块；而 Conftest（`v0.71+` / OPA `v1`）则评估 `policies/cp8_cp9_admission.rego`。将该模板保留在 `policies/witness/` 下可避免 Conftest 方言冲突，同时允许 `scripts/verify_repo.py` 与 `tests/test_ai_security_scan.py` 自动解码并验证每一个嵌入式模块。

---

## 2. CI / CD 与准入命令

在使用 `witness verify` 进行验证之前，请使用您的发布机构密钥对 `mlsecops-witness-policy.json` 进行签名（将 `REPLACE-WITH-KEY-SHA256` 替换为公钥 ID / PEM），并替换示例 DSSE 信封：

```bash
# 1. Wrap CP7 / Evidence Pack generation inside Witness + push DSSE collection to private Archivista
witness run \
  --step cp7-cp9-gate \
  --attestations git,material,product,command-run \
  --signer-file-key-path signer.pem \
  --enable-archivista \
  --archivista-server https://archivista.internal.example \
  -o cp7-cp9.witness.json \
  -- python scripts/ai_security_scan.py --mcp configs/mcp.json --model dist/model.safetensors --fail-on HIGH

# 2. Wrap the release Evidence Pack in an in-toto Statement v1 or DSSE envelope (ready for Cosign / Archivista)
python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json > evidence-pack.intoto.json
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json > evidence-pack.dsse.json

# 3. Verify artifact & provenance graph at CP9 admission using signed policy + Archivista
witness verify \
  --policy policy-signed.json \
  --publickey policy-pub.pem \
  --artifactfile dist/model.safetensors \
  --enable-archivista \
  --archivista-server https://archivista.internal.example
```

请将 `witness verify`（步骤溯源与物料/产物链）与 `conftest test --policy policies evidence-pack.json`（AI 专属的 `CP4`/`CP7`/`CP8↔CP9`/`MCP09`/`E.1.8` 准入规则）配合使用。
