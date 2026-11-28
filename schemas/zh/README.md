# 机器可读的证据包 Schema

本目录将第 11 章中的 **Evidence Pack（证据包）** 模式转化为可验证的 JSON（Draft 2020-12）。

| 文件 | 用途 |
|---|---|
| [`evidence-pack.schema.json`](../evidence-pack.schema.json) | 面向发布证据包的 JSON Schema（Draft 2020-12），与 CycloneDX 1.6/1.7 *主题*及生命周期控制点（`CP 4 / 7 / 8 / 9`）对齐，包含按作用域划分的条件 `allOf` 约束（含 `Pretraining-Distributed`）、`dataProvenance`、`localRunnerConfig`、`trainingClusterConfig`、`conformanceProfile`（`MLS-*`）、`runtimeAgentConfig` 与 `runtimeTelemetry` |
| [`mlsecops-attestation.v1.schema.json`](../mlsecops-attestation.v1.schema.json) | 规范的 `https://in-toto.io/Statement/v1` 证明信封（通过摘要匹配 `ResourceDescriptor` 主体），在 `predicateType: "https://mhaghighian.github.io/MLSecOps/attestation/evidence-pack/v1"` 下封装证据包 JSON |
| [`dsse-envelope.v1.schema.json`](../dsse-envelope.v1.schema.json) | 兼容 Cosign、**Witness** 与 **Archivista** 的规范 **DSSE** 信封（`payloadType: "application/vnd.in-toto+json"`） |
| [`evidence-pack.schema.md`](./evidence-pack.schema.md) | 完整的逐字段契约与验证行为参考 |
| [`examples/evidence-pack.example.json`](../examples/evidence-pack.example.json) | `Agentic-MCP` 完整填充示例（CycloneDX 1.6、固定 `mcpSchemaHashes`、KV 分区、SOC 遥测） |
| [`examples/evidence-pack.managed-api.example.json`](../examples/evidence-pack.managed-api.example.json) | `Managed-API` 完整填充示例（CycloneDX 1.7、`configSnapshotHash`、RAG `dataProvenance`、备份吊销） |
| [`examples/evidence-pack.pretraining.example.json`](../examples/evidence-pack.pretraining.example.json) | `Pretraining-Distributed` 完整填充示例（`FSDP`、隔离的集合通信网络、工作节点证明、检查点摘要绑定、`MLS-*` `conformanceProfile`） |
| [`examples/intoto/evidence-pack.intoto.example.json`](../examples/intoto/evidence-pack.intoto.example.json) | 封装 `Agentic-MCP` 证据包的完整 `in-toto.io/Statement/v1` 证明示例 |
| [`examples/intoto/evidence-pack.dsse.example.json`](../examples/intoto/evidence-pack.dsse.example.json) | 承载 Base64 编码 `in-toto Statement v1` 的完整 **DSSE** 信封示例，适用于 Witness / Archivista 工作流 |

## 使用方法

1. 每次发布 / 持续训练（CT）周期生成一个证据包 JSON（仓库制品、CI 构件或 GRC 导出文件）。
2. 基于 Draft 2020-12 与严格的 RFC-3339 日期时间格式进行结构验证：

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.example.json
check-jsonschema --schemafile schemas/evidence-pack.schema.json schemas/examples/evidence-pack.managed-api.example.json
```

3. 使用 Conftest / OPA 强制执行语义准入规则（`CP4` / `CP7` / `CP8↔CP9` / `MCP09`）：

```bash
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
```

4. 通过零依赖扫描器（[scripts/README.zh.md](../../scripts/README.zh.md)）验证已固定的 MCP 工具哈希，并扫描注入/SSRF/硬编码密钥：

```bash
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json --fail-on HIGH
```

另请参阅：[第 11 章 — 机器可读的证据包](../../chapters-zh/11-governance-evidence.md#机器可读的-evidence-pack)、[附录 E.4](../../chapters-zh/17-appendix-e-implementation-reference.md#e4-evidence-pack-模板)、[`policies/`](../../policies/zh/README.md)。

该 Schema 属于**社区实施指南**，而非 ISO/OWASP 强制要求的文件格式。各组织可扩展可选字段（`additionalProperties: true`）；生产环境 Level 2 及以上级别应保留 `lifecycleControlGates`（`CP 4/7/8`）、与作用域匹配的摘要绑定（`modelArtifact` 或 `managedApiConfig`）以及 `cryptographicProvenance`（`CP 9`）。
