# in-toto、DSSE、Witness 与 Archivista 供应链架构

本指南说明 **MLSecOps 发布证据包（Release Evidence Packs）**如何与 CNCF **in-toto Attestation Framework v1**、**DSSE（`Dead Simple Signing Envelope`）**、**Witness**（`in-toto/witness`）及 **Archivista**（`in-toto/archivista`）协同工作，覆盖 `CP 5`、`CP 7`、`CP 8 ↔ CP 9` 准入以及私有审计检索。

> **为何将其与 Sigstore / CycloneDX 结合？** 标准模型签名回答的是*“谁签名了这个权重文件？”*；而 **in-toto + Witness + Archivista** 回答的是*“究竟是哪一次源码提交（`git`）、哪些输入（`material`）、哪次评估退出码（`command-run`）、哪个证据包（`CP 4/7/8`）以及哪些输出（`product`）共同构成了防篡改链条——同时避免将专有模型元数据泄露到公共透明日志中。”*

---

## 1. 分层密码学技术栈

| 层级 | 规范 / 工具 | 本仓库中的制品 / Schema | 作用 |
|---|---|---|---|
| **第 4 层：签名策略 + 图存储** | **Witness** + **Archivista**（`witness run` / `witness verify`、`archivistactl`） | [`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json) · [Witness 指南](../../policies/zh/witness-README.md) | 证明实时步骤执行过程，将 DSSE 信封索引至可查询的 GraphQL + Blob 存储，并验证多步骤 `material → product` 链接 |
| **第 3 层：密码学信封** | **DSSE**（`payloadType: "application/vnd.in-toto+json"`） | [`schemas/dsse-envelope.v1.schema.json`](../../schemas/dsse-envelope.v1.schema.json) · [`evidence-pack.dsse.example.json`](../../schemas/examples/intoto/evidence-pack.dsse.example.json) | 通过 Cosign、文件密钥、Fulcio OIDC 或 HSM，使用 **PAE**（`DSSEv1 <len(type)> <type> <len(payload)> <payload>`）对 UTF-8 声明字节进行签名 |
| **第 2 层：声明绑定** | **in-toto Statement v1**（`https://in-toto.io/Statement/v1`） | [`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) · [`evidence-pack.intoto.example.json`](../../schemas/examples/intoto/evidence-pack.intoto.example.json) | 将不可变的 `subject[].digest`（`ResourceDescriptor`，严格按摘要匹配）绑定到 `predicateType` + `predicate` |
| **第 1 层：AI 控制谓词** | **MLSecOps 证据包**（`CycloneDX 1.6/1.7` 主题 + `MLS-*`） | [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) · [`policies/cp8_cp9_admission.rego`](../../policies/cp8_cp9_admission.rego) | 捕获 AI 专用门禁（`CP4` 数据/RAG、`CP7` 红队测试/未对齐、`CP8 ↔ CP9` 摘要绑定、`MCP09`、`E.1.8` `DDP/FSDP/RLHF`） |

---

## 2. 规范数据结构（已对照上游规范核验）

### A. `in-toto` Statement v1（`spec/v1/statement.md` 与 `resource_descriptor.md`）

- `_type` 必须等于 `"https://in-toto.io/Statement/v1"`。
- `subject` 是一个非空的 `ResourceDescriptor` 对象数组。每个 `ResourceDescriptor` 必须包含 **`digest`**（小写十六进制，例如 `sha256`、`sha512`）；`name`、`uri`、`downloadLocation`、`mediaType` 与 `annotations` 为可选元数据。匹配严格依赖不可变的密码学摘要。
- MLSecOps 证据包的 `predicateType` 使用 `"https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"`。
- 使用 [`scripts/ai_security_scan.py`](../../scripts/README.md) 在本地生成：
  ```bash
  python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
  ```

### B. DSSE 信封与预认证编码（`PAE`）

**DSSE** 并非直接对原始 JSON 空白字符签名，而是将 UTF-8 `Statement v1` 字节以 Base64 封装在 `payload` 中，同时附带 `payloadType: "application/vnd.in-toto+json"` 与 `signatures[]`。Witness 和 Archivista 均针对精确的 **DSSEv1 PAE** 字节序列验证签名：

```text
DSSEv1 <byte_len(payloadType)> <payloadType> <byte_len(payload)> <payload_bytes>
```

生成可用于 Witness / Cosign / HSM 签名的规范化未签名 DSSE 包装器：

```bash
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```

### C. Witness 集合（`https://witness.dev/attestations/collection/v0.1`）与策略格式

在执行 `witness run --step <name>` 期间，Witness 会运行已配置的 **attestors**（`git`、`material`、`product`、`command-run`、`slsa`），并将收集到的声明封装到一个 `predicateType` 为 `"https://witness.dev/attestations/collection/v0.1"` 的 in-toto DSSE Statement 中。

- 在 **Witness JSON 策略**（[`policies/witness/mlsecops-witness-policy.json`](../../policies/witness/mlsecops-witness-policy.json)）中，每个步骤会列出受信任的 `functionaries`（`publickey` / 密钥根）以及所需的证明 `type` URI，并附带经过 **Base64 编码**的 `regopolicies[].module` 脚本，其中定义了针对该子证明 JSON（`package commandrun`、`package git` 等）求值的 `deny[msg]` 规则。
- 通过验证需要所有 `deny` 集合均**为空**，且在完整未断裂的 `material → product` 摘要链上具有与受信任 functionary 匹配的有效密码学签名。

### D. Archivista 存储与 GraphQL 发现（`in-toto/archivista`）

由于公共 Sigstore `Rekor` 透明日志会在全球范围内暴露哈希值与签名者身份（参见[第 5 章保密性警告](../../chapters-zh/05-model-artifact-supply-chain.md#溯源与签名)），拥有专有模型的机器学习组织可以运行私有的 **Archivista** 实例（`ARCHIVISTA_ENABLE_GRAPHQL=TRUE` 且 `ARCHIVISTA_ENABLE_SQL_STORE=TRUE`）：

| 操作 | HTTP / CLI 接口 | 说明 |
|---|---|---|
| **步骤完成时自动上传** | `witness run ... --enable-archivista --archivista-server https://archivista.internal` | 默认上游 URL 为 `https://archivista.testifysec.io`；私有部署时请覆盖该地址（如启用认证可传入 `--archivista-headers "Authorization=Bearer ..."`） |
| **手动存储 DSSE 信封** | `archivistactl store <attestation.json>` 或 `POST /v1/upload` | 在 SQL 中索引主体摘要，并将原始 DSSE 对象存储在 S3/文件系统中，返回信封的 `gitoid` |
| **查询溯源图谱** | `POST /query` GraphQL：`{ subjects { edges { node { name subjectDigests { algorithm value } } } } }` | 使 `witness verify` 能够遍历关联到某模型摘要的所有上游构建/评估步骤 |
| **下载 / 离线包** | `archivistactl retrieve envelope <gitoid>` 或 `GET /v1/download/{gitoid}` | 支持隔离网络（air-gapped）仓库验证或合规归档 |
| **在 `CP 9` 准入时验证** | `witness verify --policy policy-signed.json --publickey pub.pem --artifactfile model.safetensors --enable-archivista --archivista-server ...` | 与 `conftest test --policy policies evidence-pack.json` 结合使用以实施语义级 AI 门禁 |

---

## 3. 端到端 MLSecOps 门禁映射

1. **在 `witness run` 之前（`CP 4` / `CP 5`）：** 数据集清单、模型基础权重与配置文件由 Witness `material` attestor 计算哈希，源码状态由 `git` 记录。
2. **在 `witness run --step cp7-cp9-gate` 期间（`CP 7`）：** 静态扫描（`ai_security_scan.py`）与红队测试套件平稳执行；`command-run` 捕获不可伪造的 `exitcode == 0`，同时 `product` 对输出（包括证据包 JSON）计算哈希。
3. **在 `CP 8 ↔ CP 9` 准入时：**
   - 将最终证据包封装为 DSSE（通过 `--emit-dsse` 或由 Witness/Cosign 签名）并存入私有 **Archivista**。
   - **同时**运行 `witness verify`（证明从 git/materials 到检查点的密码学链完整性并拒绝非零退出码）**和** `conftest test --policy policies`（证明 `agentMisalignmentScore <= 0.15`、`boundToCp9Digest` 匹配、`MCP09` schema 固定以及 `E.1.8` 集群隔离）。
