# 变更日志（Changelog）

本文件记录《MLSecOps 参考模型与实践指南》（MLSecOps Reference Model & Practical Guide）的所有重要变更。

## [Unreleased]

## [2.0.1] — 2026-12-23

### Changed

- **波斯语（`fa`）文档全文润色重写** — 将全部 46 个波斯语文档文件（`README.fa.md`、`GETTING-STARTED.fa.md`、`chapters-fa/01–17`、`TABLE-OF-CONTENTS.md`、`references/fa/`、`policies/fa/`、`schemas/fa/`、`scripts/` 与 `i18n/fa/`）重写为自然流畅的波斯语技术文档，同时完整保留所有标题、锚点、Mermaid/代码块、链接、控制项 ID 与指标。
- **README 与 CI 工作流精简** — 从 `README.md`、`README.fa.md` 与 `README.zh.md` 移除重复的 Markdown 对比表格（保留本地化对比图与参考文档链接），移除冗余的 `dco.yml` 与 `docs-check.yml` PR 门禁工作流，并同步更新 `CONTRIBUTING.md` 与 `DCO.md`。

## [2.0.0] — 2026-11-29

### Added

- **标准一致性配置文件（`MLS-*`）、`in-toto` v1 / DSSE / Witness / Archivista 与受控基准测试** — 在 `schemas/evidence-pack.schema.json` 中添加了正式的机器可验证 `conformanceProfile`（覆盖 Level 1–3、包含 `MLS-AG-03` 的 `MLS-*` 控制项 ID）；通过 `schemas/mlsecops-attestation.v1.schema.json`、`schemas/dsse-envelope.v1.schema.json`、`--emit-intoto`、`--emit-dsse` 以及 `schemas/examples/intoto/` 示例，将 Evidence Pack 封装为规范的 `https://in-toto.io/Statement/v1` + **DSSE（`application/vnd.in-toto+json`）**；新增 **Witness**（`in-toto/witness`）与 **Archivista**（`in-toto/archivista`）策略/工作流（[`policies/witness/`](../../policies/zh/witness-README.md) 与 [`references/INTOTO-WITNESS-ARCHIVISTA.md`](../../references/zh/INTOTO-WITNESS-ARCHIVISTA.md)）；在 [`references/STANDARDS-ALIGNMENT.md`](../../references/zh/STANDARDS-ALIGNMENT.md) 中添加了与 `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`、`CSA MAESTRO (L1–L7)`、`MITRE ATLAS`、`ISO/IEC 42001` 和 `NIST AI RMF` 的完整映射对照；将具体的 AISVS 控制措施集成至 Schema、策略与静态 MCP 检查中（`quantizationReEvaluated`、`metadataTagsImmutable`、`embeddingAnomalyQuarantineActive`、`samplingParamsBounded`、`skillsPinned`、`pdpTimeoutFailClosed`、`mcpLaunchConfigBound`、`mcpElicitationNoSecrets`、`senderConstrainedTokensRequired`、`rewardModelHackingChecked` 以及 `MCP-REF-01`、`MCP-SCHEMADEPTH-01`、`MCP-ELICIT-01`）；在 `Appendix E.1.8` + `trainingClusterConfig` + Rego 规则中将适用范围扩展至分布式 `DDP`/`FSDP`/`RLHF`/`DPO` 预训练集群；并新增 `scripts/eval_benchmark.py` + [`references/EVALUATION-BENCHMARK.md`](../../references/zh/EVALUATION-BENCHMARK.md)（在确定性 CVE 模式及良性/多语言测试夹具上达到 `12/12` 对抗样本召回率、`0/6` 误报率、`1.438 ms` 中位延迟、`7/7` 策略准确率）。
- **`scripts/ai_security_scan.py` 与 `tests/test_ai_security_scan.py`** — 快速、零依赖、O(header)/O(N) 静态安全扫描器，覆盖：不可见 Unicode Tag / Bidi 走私（同时保留合法的 ZWNJ/ZWJ）、NFKC 同形异义字及 HTML 注释混淆的 MCP 工具投毒、未固定版本的 Shadow MCP `npx`/`uvx`/`bunx`/`pnpx`/`pipx`/`docker`/`podman` 及 Shell 执行（支持 `mcpServers`、VS Code `servers`、通配符 `autoApprove`/`alwaysAllow`/`dangerouslySkipPermissions` 以及跨映射遮蔽）、远程 `$ref` SSRF（`MCP-REF-01`）、嵌套过深/体积过大的 Schema DoS（`MCP-SCHEMADEPTH-01`）、MCP Elicitation `requestedSchema` 表单中的凭据/支付字段（`MCP-ELICIT-01`）、十进制/八进制/十六进制/IPv6 SSRF、明文端点与内联/URL 密钥、规范 `mcpSchemaHashes` 固定/Rug-Pull 验证（含 Evidence Pack `mcpTools`）、抽象 VM 栈+备忘录 `pickletools` Protocol 0–5 反汇编（捕获 `MEMOIZE`/`BINGET`/`BINUNICODE8` 及 `asyncio`/`marshal` `CVE-2025-10157` 小工具）、ZIP 多态文件（Polyglot）、本地/中央目录文件名欺骗（`CVE-2025-1945`）、CRC-32 异常（`CVE-2025-10156`）、伪装无扩展名归档 Pickle、TorchScript `.py`、Keras `Lambda`、HuggingFace `auto_map` / Jinja2 SSTI（`|attr()` 绕过）、超过 64 KB 的有界二进制 GGUF KV 遍历（`CVE-2024-34359`）、支持变长整数（varint）的 ONNX `external_data` 路径遍历（`CVE-2024-5187`）、NumPy `.npy` 对象 Pickle（`CVE-2019-6446`）、符号链接/畸形 JSON 防护，以及 Safetensors 缓冲区重叠/越界（OOB）校验。
- **更深入的 Rego 与 K8s 检测规则** — `policies/cp8_cp9_admission.rego` 强制校验 `sharedResponsibilityRecord` 负责人、`CP7` 量化门禁（`agentMisalignmentScore <= 0.15`、`redTeamPhasesCompleted >= 4`）、`dataProvenance` PII/备份撤销、`localRunnerConfig` TCP 隔离（`E.1.7`）、`runtimeTelemetry.rawPromptLoggingDisabled`、不区分大小写的 `aisbom:unreadable`、兼容多模型的 CycloneDX `components` SHA-256 格式/弱哈希拒绝、OWASP `ASI02`/`ASI03` `intentGateEnabled`、`ASI06` `memoryProvenanceVerified`、`ASI07`/`ASI08` `delegationDepthMax <= 4`、MCP 采样上限，以及 SSRF/明文端点/被遮蔽 `serverName` 检查；`policies/k8s/inference_workload.rego` 新增 `--trust-remote-code`、明文环境变量及 CLI 参数令牌密钥、容器级 `runAsUser: 0`/`runAsNonRoot: false`/`seccompProfile: Unconfined`/`procMount: Unmasked`/非 `NET_BIND_SERVICE` 权限覆写防护、`--allowed-local-media-path` 根路径 LFI 防护、`hostNetwork`/`hostPID`/`hostIPC`/`hostPath`/`hostPort`、非空 `vLLM` `VLLM_API_KEY`/`--api-key` 认证、阻断公网 `LoadBalancer`/`NodePort`/`externalIPs` `Service` 暴露、`readOnlyRootFilesystem`，以及 `resources.limits.memory`。
- **多语言版本（FA / ZH）** — 完整无损的 **波斯语（`fa`）** 与 **简体中文（`zh`）** 版本，并配套多语言 GitHub Pages（默认英文）：`chapters-fa/`、`chapters-zh/`、`README.fa.md` / `README.zh.md`、`mkdocs.fa.yml` / `mkdocs.zh.yml`、`i18n/`，以及本地化的 schemas / policies / references 配套文档。

### Changed

- **QA 与性能重构** — 将 `scripts/verify_repo.py` 重构为单遍 HTML 解析（BeautifulSoup 遍历次数减少约 2 倍）、预标准化 `.mmd` 查找、严格标准库 RFC-3339 `date-time` 校验、`CITATION.cff`/`mkdocs.yml`/`prepare_pages.py` 版本同步、自动化 `tests/` 发现，并在 `schemas/evidence-pack.schema.json` 中新增 `minLength`/`timestamp` 正则模式及 `runtimeAgentConfig` `ASI02`/`ASI06`/MCP 传输字段。
- **提升 ISO/IEC 27090:2026 为主要标准并开展同类框架对比** — 将 **ISO/IEC 27090:2026**（*Cybersecurity — AI — Addressing security threats and compromises to AI systems*，Clauses `5–7` 与 `Annexes A–C`）提升为范围重叠处优先于 OWASP 的主要技术 AI 安全基线（覆盖 `README.md`、`GETTING-STARTED.md`、第 `1–12` 章、第 `14` 章及[第 15 章附录](../../chapters-zh/15-conclusion-appendix.md#附录isoiec-270902026-条款交叉引用)），同时认可 `OWASP AI Exchange` 作为开放贡献者/配套参考的地位，并在 `README.md` 中增加了透明的对比表与局限性说明章节。
- **全仓库文档对齐** — 新增 [`scripts/README.md`](../../scripts/README.md)（记录每条 `MCP-*`/`MODEL-*` 扫描规则与验证工作流）；扩展 [`schemas/`](../../schemas/zh/README.md)（`evidence-pack.schema.md`、`evidence-pack.example.md`）与 [`policies/`](../../policies/zh/README.md)（`cp8_cp9_admission.md`、`policies/k8s/README.md`）规则表；更新 `README.md`、`GETTING-STARTED.md`、`CONTRIBUTING.md`、`DESIGN.md`、`SECURITY.md`、`GOVERNANCE.md`、`RELEASING.md`、`RELEASE_NOTES.md`、`RELEASE-INTEGRITY.md`、`releases/v1.4.0-RELEASE-BODY.md`、`releases/README.md`、PR/Issue 模板以及第 5、7、8、11、12、16 和 17 章，使其与所有可执行 Schema、策略及静态检查完全一致。
- **仓库根目录清理** — 移除 `promotion/`（超出参考模型目录范围的 Medium 草稿）；将 Search Console 资源从 `seo/` 移至 `.github/seo/`（同步更新 Pages/`prepare_pages`/`inject_google_verification`/manifest/`RELEASING.md`）；忽略本地 `_log_*/` 构建残留目录。

## [1.4.0] — 2026-11-25

### Added

- **向量数据库备份/快照撤销** — 第 4 章嵌入泄漏：数据撤销必须覆盖副本、冷备份、快照与缓存（澄清分类与 DLP 的区别）；第 7 章重建索引剧本（Reindex Playbook）扩展至撤销与离线副本清除。
- **Docker Model Runner / OCI 模型制品** — 第 5 章分发层控制；附录 E.1.7 开发者本地架构卡（含 `_e17.mmd`/`.png`）；第 12 章 CP 7 本地兼容 OpenAI 的运行器；第 16 章明确区分 DMR ≠ K8s 服务；第 2 章/第 11 章补充威胁模型与 Shadow AI 卫生交叉链接。
- **`schemas/`** — 机器可读的 Evidence Pack JSON Schema（`evidence-pack.schema.json`，Draft 2020-12，对齐 CycloneDX 1.6/1.7 主题），附 `Agentic-MCP`（`evidence-pack.example.json`）与 `Managed-API`（`evidence-pack.managed-api.example.json`）示例，以及类型化的 `dataProvenance`、`localRunnerConfig` 和 `runtimeTelemetry` 字段节。
- **`policies/`** — OPA/Conftest 准入控制示例（`cp8_cp9_admission.rego` + `cp8_cp9_admission_test.rego` 单元测试 + 负向测试夹具）以及 Kubernetes 推理工作负载加固套件（`policies/k8s/inference_workload.rego` + 单元测试 + YAML 夹具）。
- **工具链与 CI** — `dependency-audit.yml`（`pip-audit`）；`handbook-artifacts.yml` 在 `v*.*.*` 标签上自动附加 DOCX/PDF（+ 校验和）而不提前发布草稿 Release；`docs-check.yml` 通过 `scripts/verify_repo.py` 验证 JSON Schema（`check-jsonschema` + `jsonschema`）并运行固定 SHA-256 的 Conftest（`v0.71.1`）。
- **内容扩充** — CP8↔CP9 TOCTOU / 强准入控制指南；二进制文件头供应链说明（第 5 章）；跨模型 KV 复用（第 7 章）；作为内部威胁的智能体（第 8 章）；SOC 主动防御说明（第 10 章）；机器可读 Evidence Pack（第 11 章）；GenAI 红队阶段（第 12 章）；OpenSSF 角色画像 + PQC 路线图说明（第 14 章）；准入摘要绑定（第 16 章）。

### Changed

- **参考模型定位与框架表述** — 在 `README.md`、`GETTING-STARTED.md`、`GOVERNANCE.md`、`CONTRIBUTING.md`、`CITATION.cff`、`mkdocs.yml`（`site_name` 与完整侧边栏导航，含 `Reference Artifacts` 与 `Project` 章节）、`.github/prepare_pages.py`、`scripts/build-docx.py`、`references/AARM-ALIGNMENT.md`、第 1、2、15 章、`TABLE-OF-CONTENTS.md`、`RELEASING.md` 及 `promotion/` 中统一将项目定位为 **MLSecOps Reference Model & Practical Guide**（保留明确的*非官方 OWASP/NIST/ISO/OpenSSF* 及*非法律建议*边界声明）。
- **`Operational & scope notes` 规范** — 将各章中的 `Author practical guidance` 区块替换为 `Operational & scope notes`，更新第 15 章来源可追溯性规范，并移除自我贬损式免责声明。
- **`schemas/` 与 `policies/` 加固** — 强制执行 Draft 2020-12 `allOf` 条件约束（`Managed-API` 必须包含 `managedApiConfig.configSnapshotHash`；非托管范围必须包含 `modelArtifact.sha256Digest`；`Agentic-MCP` 必须包含带 `killSwitchEnabled` 与 `scopedCredentialsRequired` 的 `runtimeAgentConfig`）；将 `policies/cp8_cp9_admission.rego` 切换至 `package main`（匹配 Conftest CLI 默认值），强制阻断式 `CP4`/`CP7`/`CP8` 状态，正则校验 SHA-256 摘要格式及非占位符 `signatureMethod`，并封堵 `undefined` 失效开放（fail-open）路径（`metadata.systemScope`、`boundToCp9Digest`、`currentSchemaHash`、`scopedCredentialsRequired`）。
- **`scripts/generate_release_manifest.py` 与 `scripts/build-docx.py`** — 将 `SHA256SUMS` 覆盖范围扩展至 `scripts/*.py`、`scripts/templates/README.md`、`assets/javascripts/*.js`、`promotion/*.md`、`releases/*.md`、`seo/*`、`.github/workflows/*.yml`、`.github/*.py`、`RELEASING.md` 和 `RELEASE_NOTES.md`；在 `scripts/build-docx.py` 中新增模板下载的 SHA-256 摘要校验，并将默认输出命名更新为 `MLSecOps-Reference-Model-v{version}.docx`。
- **图表与构建流水线** — 新增附录 `E.1.7` 图表（`_e17.mmd`/`.png`），将 `_06.mmd`/`.png` 对齐为 `CP4`/`CP7`/`CP8` -> `CP9`，在 `assets/javascripts/mermaid-init.js` 中添加深色模式（`slate`）与 `securityLevel: "strict"` 支持（移除 UTF-8 BOM），对 `.github/prepare_pages.py` 与 `scripts/build-docx.py` 中的 Mermaid+PNG 渲染去重，并加固 `handbook-artifacts.yml`（`--with-deps chromium` 及 `gh release upload`/`--draft`）。
- **RELEASING / DESIGN / SECURITY / RELEASE-INTEGRITY** — 在 `README.md`、`RELEASE-INTEGRITY.md`、`releases/README.md` 和 `DESIGN.md` 之间对齐 PDF/DOCX CI 附件策略；为 `v1.4.0` 更新 `SECURITY.md` 受支持版本表；保持使用 **`pip-audit`** 进行依赖监控（在 #27/#35 后禁用 Dependabot 自动 PR）。

### Fixed

- **发布工作流与历史记录修复** — 修复 `.github/workflows/release.yml`（`SHA256SUMS.sigstore.json` 文件名引用及按标签提取变更日志），恢复 `RELEASE_NOTES.md` 中缺失的 `## v1.1.0` 标题，恢复 `releases/README.md` 中缺失的 `## v1.1.3` 条目并修正错误的 `v1.0.1` Zenodo DOI（`10.5281/zenodo.21206781`），并在 `mkdocs.yml` 中设置 `edit_uri: ""`。
- **链接、锚点、目录与交叉引用** — 在 `.github/prepare_pages.py` 中将标题锚点的 `--` 规范化为 `-`，修复各章及文档中损坏的内部/外部链接，补全 `TABLE-OF-CONTENTS.md`，将附录 `E.1.7` 置于 `E.1` 参考文献之前并在第 17 章添加 `E.4` YAML 到 JSON 的映射，同步 `RELEASING.md` 与 `README.md`，并解决第 1、11、12、15 和 16 章的内容不一致问题。

## [1.3.0] — 2026-10-22

### Added

- **NIST Cyber AI Profile (IR 8596 iprd)** — 针对 Secure 主题的 CSF 2.0 社区配置文件映射：第 11 章专节、第 15 章附录卡片、第 5 章 AI SBOM/`GV.SC-02` 说明、第 8 章 AI NHI/最小权限（`PR.AA`）、第 10 章四类 AI 流量分类 + IR 元数据（数据集/超参数）、学术界 CTI（`ID.RA-02`）。明确标注为初步草案 — 不构成认证声明。
- **第 12 章 L6** — 澄清 NeMo Guardrails、Meta Llama Guard 与 Guardrails Hub LlamaGuard7B（已归档的 Hub 仓库）之间的区别。

### Changed

- **发布决策措辞** — 在 README、Getting Started、第 1–2 章、第 6 章及附录 E 中统一规范：在 **4、7、8** 处设置阻断式发布决策（7 适用于 Level 2+）；在存储/部署前的 **9** 处设置强制性完整性检查点（不与同类型的第四个“发布决策”相混淆）。
- **SOC / 基线隐私保护** — 将隐私感知的提示词/响应处理与 MUST 遥测同置一处（第 6 章最低基线、第 10 章 SOC 优先级排序及“仅三项控制”）。
- **导航修复** — 第 7 章目录（去重 MCP；新增 LLM 验证）；修复 Level 1 与 AI Compute Hijacking 内部锚点。
- **范围清晰度** — 指南手册 ≠ 捆绑式 CI 产品（Getting Started + README Implementation Reference 说明）。
- **依赖管理** — 禁用 Dependabot（移除 `.github/dependabot.yml`）；通过维护者 PR 手动跟踪 Action/pip 版本升级。
- **OpenSSF Best Practices** — 获得 [Passing](https://www.bestpractices.dev/projects/15668)（Metal）与 [baseline-2](https://www.bestpractices.dev/projects/15668)；README 分别嵌入两枚徽章。有意不使用 Scorecard（文档类指南手册）。
- **Baseline-2 就绪度** — DCO（`DCO.md` + PR 检查）、`CONTRIBUTING.md` 中的依赖/构建文档、`GOVERNANCE.md` 中的成员/角色、`DESIGN.md`、发布完整性（`RELEASE-INTEGRITY.md` + 清单脚本 + Create Release 工作流中的已签名 `SHA256SUMS`）、扩展版 `SECURITY.md`（CVD 公开披露、密钥管理、仓库安全评估）。

### Clarified (same version — reader confusion pass)

- **Getting Started** — 术语卡（CP vs Level vs Evidence Pack）、框架顺序、角色路径（每条 5 个链接）、拆分 Level 1 与 Level 2+ 基线以避免将生产环境 MUST 要求与基础要求混为一谈。
- **CP8 与 CP9 顺序** — 修正附录 E.2 流程图/表格（发布决策 → 完整性检查点 → 部署）；对齐第 6 章决策卡 + Stage→control-point 措辞；对齐第 1 章 / README / 第 2 章 / 第 11 章策略示例。
- **术语表** — `Control point`、`Release decision`、`Integrity checkpoint`、`Maturity Level`；`Baseline`（指标）≠ 最低安全基线。
- **NeMo / Llama Guard / Hub** — 第 12 章速览表与第 15 章工具列表中的三方区分。
- **NIST IR 8596 映射** — 更严谨的 iprd / 非认证导语；发布行包含 CP7；将 CP9 与 Evidence Pack/AI-BOM 主题分离。
- **已填充的 Evidence Pack 示例** — 附录 E.4 托管 RAG 示例。
- **第 14 章起始控制项 / Level 表格** — CP 9 托管 API 替代方案；目录消除重复的“Secure by design”/“Practical principle”标签歧义。

### Citation

- 在为 v1.3.0 铸造特定版本 Zenodo DOI 之前，请通过概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) 进行引用。

## [1.2.1] — 2026-08-15


### Changed

- **引用 / Zenodo** — v1.2.1 的版本 DOI 为 [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241)（概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)）。

- **图表** — 从 `assets/diagrams/source/*.mmd` 恢复内联 Mermaid 代码块并保留 PNG 回退图（共 29 张图表）；在 MkDocs Pages 上启用 Mermaid 渲染。附录 E `_10`–`_21` 保持以 SVG/PNG 为主（无 `.mmd`）。

## [1.2.0] — 2026-08-15

### Changed

- **引用 / Zenodo** — v1.2.0 的版本 DOI 为 [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726)（概念 DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)）。

- **附录 E.7.3 示例 C** — 深化纵深安全设计组合：调用方→引擎 authN（而非“到 GPU”）；网关服务路径 authZ；网关**覆写** vLLM `cache_salt`（`CVE-2025-46570` / ≥ 0.9.0）；safetensors 白名单搭配针对旧格式文件的 ModelScan；失效关闭准入控制 + Kyverno HA；LoRA↔`base_model_digest`；MIG K8s 与 VM 的措辞区分；MPS 不提供隔离；LeftoverLocals NVIDIA 细微差异 + KV/VRAM 清理卫生；凭证生命周期；不含原始提示词的遥测。重新生成了图表 `_16`–`_18`。

- **附录 E.7.3 / 第 7 章 — 网关 + 前缀缓存信任边界断裂** — 引擎密钥 ≠ 租户 PEP；省略 `cache_salt` ⇒ 即使在 vLLM ≥ 0.9.0 上也会全局共享；采用稳定（而非每请求随机）的网关覆写盐值；复用隔离 ≠ 容量隔离；在共享副本上优先使用密码学安全的前缀哈希。参考来源：vLLM 前缀缓存文档、cache-salting RFC #16016、`CVE-2025-46570`。

## [1.1.3] — 2026-07-26

### Added

- **第 7 章 — KV Cache 安全** — Transformer KV Cache 入门（非独立 AI 产品）；直接重构威胁（反演 / 碰撞 / 注入，**KV-Cloak**）vs 跨租户前缀时序侧信道（**PromptPeek**）；Cache-Augmented Generation（`CAG`）关联与持久缓存控制；带成熟度标签的控制表；来自多租户章节、附录 E.1.3 及第 16 章 GPU 隔离的交叉链接。引用文献：Luo et al. NDSS 2026、Wu et al. NDSS 2025、Chan et al. 2024（`CAG`）。
- **站点 / 维护者链接** — 文档站点页脚与主页链接至 [mhsec.me](https://mhsec.me)。

## [1.1.2] — 2026-07-25

### Added

- **第 7 章 — 提示词注入防御：从过滤器到架构设计** — L0–L3 防御层（运行时过滤器、指令层级、聚光灯标记 [spotlighting]、双 LLM / 结构化模式、IFC/能力机制）；引用 Wallace et al. (2024)、Hines et al. (2024)、Willison (2023)、Debenedetti et al. CaMeL (2025)、Beurer-Kellner et al. 设计模式 (2025)、Costa et al. FIDES (2025)、AgentDojo (2024)。
- **安全设计章节（第 1、4、7、8 章）** — 补充提示词注入防御层的授权与输出通道默认安全策略：假设注入必然发生公理与模型外授权（第 1 章）；禁止直接持有数据存储凭证 / 授权服务模式（第 4 章）；带凭证隔离的身份传播、模型受控参数约束、租户内向量库 RLS 预过滤及零外泄渲染（第 7 章）；智能体永不自选权限范围（委托身份 / NHI 身份）、工具边界凭证隔离、编排器驱动的审批界面与结构化受限自治（第 8 章）；附录 E.1.1 租户内 RLS 访问模型行及 E.1.4 身份/数据访问行；恢复目录第 8 章标题。映射至 OWASP `LLM01`/`LLM02`/`LLM06`/`LLM08`、OWASP Top 10 for Agentic Applications（`ASI02`/`ASI03`/`ASI08`/`ASI09`）、OWASP Non-Human Identities Top 10、RFC 8693、MITRE ATLAS、CSA AARM 及 EchoLeak（`CVE-2025-32711`）。（[PR #5](https://github.com/MHaghighian/MLSecOps/pull/5)，由 [@ariangh001](https://github.com/ariangh001) 贡献）
- **工具成熟度标签**（`Mature` / `Emerging` / `Research/Lab`）加入第 11–12 章 MCP/网关表格；Evidence Pack MCP 控制项按能力（静态扫描报告）表述，而非单一产品名称。

### Changed

- 第 8 章智能体防御层与第 9 章反模式：指出仅靠检测的注入防御的局限；对齐附录 E.1.4 / 威胁模型模板。
- 第 15 章参考文献与生产检查清单更新，纳入设计级提示词注入参考资料及 MCP 扫描能力表述。

### Fixed

- **GitHub Pages / 站点地图 URL** — 账号更名后，`site_url`、`robots.txt` 和文档链接现已全部使用 `https://mhaghighian.github.io/MLSecOps/`（旧域名 `l4tr0d3ctism.github.io` 返回 404 并导致 Search Console 站点地图读取失败）。

## [1.1.1] — 2026-07-16

### Fixed

- **恢复 Issue #1 参考来源区块** — 将 PR #3 中压缩的 `> *Refs - …*` 行还原为第 1–17 章各节独立的 `### References / Source mapping` 区块，并保留该次评审修正后的框架 ID 与内容。

### Changed

- 社区评审合并（[PR #3](https://github.com/MHaghighian/MLSecOps/pull/3)，由 [@Ali-Razmjoo](https://github.com/Ali-Razmjoo) 贡献）：引用修正（ATLAS/OWASP ID）、范围澄清、Evidence Pack / 成熟度措辞、第 3 阶段命名、第 6 章实战示例及相关章节编辑。
- **发布打包方式** — GitHub Releases 不再附加 PDF 和 DOCX，站点亦不再提供下载链接；需要时可使用 `scripts/build-docx.py` 在本地生成。

### Removed

- 从 README、GETTING-STARTED、MkDocs 及 GitHub Pages 中移除 **GUIDE-SUMMARY.md** 及相关摘要导航/链接。
- 从 README、Getting Started 及发布页面移除预构建的 **PDF / DOCX** 下载链接（构建脚本保留）。

### Added

- **[references/AARM-ALIGNMENT.md](../../references/zh/AARM-ALIGNMENT.md)** — 对 CSA AARM（Autonomous Action Runtime Management）的补充映射；从第 8 章与 GETTING-STARTED 链接至此。

## [1.1.0] — 2026-07-11

### Added

- **按章节可追溯性（Issue #1）** — 为第 1–17 章的每个主要 `##` 章节添加 `References / Source mapping` 区块；在第 15 章新增[可追溯性规范](../../chapters-zh/15-conclusion-appendix.md#可追溯性与来源映射规范)；同步更新 CONTRIBUTING/GOVERNANCE 要求。
- **OWASP AI Exchange 整合** — 在适用处建立互补定位与按节来源映射：第 1 章 Exchange 关系；第 2 章 AI 资产清单 + 风险工作流；第 5 章投毒分类法 + 模型窃取路径；第 6 章三类测试；第 7 章增强数据、下游注入、验证缺口；第 12 章周期表交叉引用；`GETTING-STARTED.md` 资源选择器；第 15 章 Exchange 引用。
- **第 1 章 — 为何本指南重要** — 明确读者价值主张、学习成果与实用收获（[Issue #2](https://github.com/MHaghighian/MLSecOps/issues/2)）。
- **第 1 章 — 指南概览** — 在摘要（Abstract）后补充受众、目标、产出与范围摘要。

### Changed

- **第 1 章** — 引言润色：过渡句、段落拆分、生命周期导语，以及依据社区评审的措辞修改。
- **第 1–17 章** — 框架来源映射审计：将 OWASP LLM/ML Top 10 ID、MITRE ATLAS 技术、NIST AI RMF、ISO/IEC 42001、OpenSSF 及 OWASP AI Exchange 永久链接与章节主题对齐。
- **GETTING-STARTED.md** — 5 分钟快速开始（Quick Start）、*AI 安全新手？*（*New to AI Security?*）路径、重命名生产基线章节、*何时使用本指南 vs. OWASP AI Exchange*。
- **TABLE-OF-CONTENTS.md** — 为第 1 章补充 *Why this guide matters* 与 *What this guide adds* 条目；可追溯性规范；Exchange 相关章节（第 1–2、5–7、12 章）。
- **第 7 章** — 移除摄取安全（Ingest security）下重复的增强（augmentation）区块（仅保留交叉引用）。
- **第 12 章 / 第 15 章附录 B** — 同步 MITRE ATLAS 表格（`AML.T0066`、`AML.T0034`）。
- **第 13 章** — LangChain 案例研究：在 CVE-2025-27520 旁补充 CVE-2025-68664。
- **prepare_pages.py** — 为 MkDocs 重写带锚点的 `GETTING-STARTED.md#…` 链接；站点首页横幅更新为 v1.1.0。
- **README.md** — 将 OWASP AI Exchange 列入框架清单；版本与下载链接更新为 v1.1.0。
- 将第 1 章、TOC、README、CITATION.cff、CONTRIBUTING、GOVERNANCE、SECURITY、RELEASE_NOTES 及 releases README 中的版本字符串统一对齐为 **v1.1.0**。

## [1.0.1] — 2026-07-05

### Added

- **Zenodo DOI** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781)，用于长期学术引用。
- **Zenodo 归档发布** — 不含指南内容变更；用于在 GitHub–Zenodo 集成后触发 DOI 生成。

## [1.0.0] — 2026-07-05

### Added

- **GitHub Release v1.0.0**，附带 DOCX 与 PDF（`MLSecOps Practical Reference Guide`）。
- 与 Markdown 源文件对齐的可打印版本（16 章 + 附录 E）。
- `assets/diagrams/` 中的 **图表 PNG 资源**（26 张静态 Mermaid 导出图）。

### Changed

- 版本号由 **v0.1.2**（公开测试版）升至 **v1.0.0** — 冻结内容范围以供引用。
- 将 README、TOC 与站点横幅对齐至 v1.0.0。

## [0.1.2] — 2026-07-05

### Added

- **GitHub Pages** 文档站点：https://mhaghighian.github.io/MLSecOps/ （MkDocs Material、Mermaid）。
- 公开测试版 README 重构：快速开始、下载、社区反馈、发布文档。
- [GETTING-STARTED.md](../../GETTING-STARTED.zh.md)、[RELEASING.md](https://github.com/MHaghighian/MLSecOps/blob/main/RELEASING.md)、[releases/README.md](https://github.com/MHaghighian/MLSecOps/blob/main/releases/README.md)。
- **第 16 章** Kubernetes 部署参考。
- **附录 E：实施参考（Implementation Reference）** — 架构卡、决策矩阵、威胁模型模板、Evidence Pack 模板、操作剧本、主控制矩阵。
- **如何使用本指南**（第 1 章）与基于角色的快速开始（README、文档站点）。
- **托管 AI 服务安全参考**（第 2 章）与含 Evidence Pack 字段的 **附录 D** 检查清单。
- **智能体章节优先级 2**：思考–行动循环（think–act cycle）、对话操纵、数据外泄模型、防御层、安全生命周期、KPI。
- **LLM 验证方法**（第 7 章），作为对 OWASP LLMSVS 的补充。
- **定位**：*MLSecOps Practical Reference Guide*；第 1 章与最终结论中的 **本指南的增量价值（What this guide adds）**（四项可落地贡献）。
- GitHub Actions 工作流：`pages.yml`、手动触发的 `release.yml`（v1.0+）。

### Changed

- README：上线文档站点链接；更新贡献者与治理文档。
- 在 CI 中从 `chapters-en/` 构建 MkDocs 站点（移除已提交的 `docs/` 目录树）。
- **第 3 章**精简：已证实威胁前置；新兴议题移入汇总表（约 450 行 → 约 170 行）。
- 第 12 章工具命令重新标注为可选附录；第 12 章阅读说明：主映射 vs 可选 CLI 附录。
- 移除 `examples/` 目录；第 16 章仅指向上游厂商参考资料。
- 将 README、TOC 与引用文本对齐至 Practical Reference Guide 定位。

### Fixed

- 统一第 1、6、9、11、15、16 章的生命周期术语（`control points`、`release decisions`、`Integrity and Provenance`）。
- 调整第 15 章中的附录顺序（A → B → D）。

## [0.1.1] — 2026-06-21

### Fixed

- 规范化**策略门禁（policy gate）**模型（第 4、7、8 阶段）vs 完整性检查点（第 9 阶段）；解决最低基线冲突。
- 修正检索/RAG 语料投毒对应的 **OWASP LLM04** vs **LLM08** 映射（附录 A、声明对照表）。
- 修正 **MITRE ATLAS** AI 蠕虫映射（与记忆投毒之间不存在虚假的 1:1 ID 对应）。
- 缓和结论中非标准的过度声明；澄清 **OpenSSF** 关系（独立、非官方隶属的指南）。
- 规范案例研究引用以及 **已记录事件（Documented incident）** vs **示例性模式（Illustrative pattern）** 标签。
- 移除未经核实的工具引用（`BlackVault`）；新增针对提示词日志记录的隐私/GDPR 章节；新增 Feature Store、LoRA/PEFT、MCP 章节。
- 明确成熟度 Level 3 标准（基于流程，而非“零事件”）；第 3 章伦理专栏。

### Added

- `examples/evidence-pack-schema.json` — 入门级 Evidence Pack Schema。
- `GOVERNANCE.md`、`CHANGELOG.md`。

## [0.1.0] — 2026-06

初始公开草案：15 章内容、MkDocs 站点、威胁/控制映射、成熟度路线图。
