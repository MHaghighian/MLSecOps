# 证据包示例实例

由 `check-jsonschema`、`scripts/verify_repo.py`、`conftest test` 与 `scripts/ai_security_scan.py` 持续验证的完整填充证据包实例：

| 实例 | 作用域 / 格式 | 演示的关键控制项 |
|---|---|---|
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | `Agentic-MCP`（CycloneDX `1.6`） | `CP4`/`CP7`（`8` 个红队测试阶段、`0.02` 失对齐评分）/`CP8↔CP9` 匹配的 `sha256:aaaa...`、`ML` 组件哈希对齐、`tenantKvPartitioned: true`、`killSwitchEnabled`、`scopedCredentialsRequired`、`intentGateEnabled`、`memoryProvenanceVerified`、`delegationDepthMax: 2`、通过 HTTPS 固定的 `payments-mcp` `tools/list` SHA-256，以及 `rawPromptLoggingDisabled: true` |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | `Managed-API`（CycloneDX `1.7`） | 将 `CP8` `boundToCp9Digest` 绑定至 `managedApiConfig.configSnapshotHash`（`sha256:cccc...`），包含第 4/7 章 `dataProvenance`（`piiScanResult: "PASS"`、`vectorIndexVersionHash`、`backupRevocationVerified: true`）、`signatureMethod: "managed-config-snapshot"` 与 SOC 遥测 |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | `Pretraining-Distributed`（`E.1.8`） | Level 2 `MLS-*` `conformanceProfile`、`FSDP` 集群拓扑、`collectiveNetworkIsolated: true`、工作节点证明、已签名检查点摘要绑定、`preferenceDataProvenanceVerified` 以及 `intermediateStageValidated: true` |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | `in-toto.io/Statement/v1` | 规范的 SLSA/`in-toto` v1 证明信封（通过摘要匹配 `ResourceDescriptor`），在 `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` 下封装 `Agentic-MCP` 证据包 |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | `DSSE`（`application/vnd.in-toto+json`） | 兼容 **Witness**（`in-toto/witness`）、**Cosign** 与 **Archivista**（`in-toto/archivista`）的规范 Base64 封装 DSSE 信封 |

- Schema 定义与规则：[evidence-pack.schema.md](./evidence-pack.schema.md) · [schemas README](./README.md) · [in-toto、Witness 与 Archivista 指南](../../references/zh/INTOTO-WITNESS-ARCHIVISTA.md)
- 准入失败样例（Conftest 负向测试夹具）：[`policies/testdata/`](../../policies/testdata/evidence-pack.fail-digest.json)

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies schemas/examples/evidence-pack.pretraining.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-intoto schemas/examples/evidence-pack.example.json
python scripts/ai_security_scan.py --emit-dsse schemas/examples/evidence-pack.example.json
```
