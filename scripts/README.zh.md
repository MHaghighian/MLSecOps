# 配套脚本与验证工具

支撑 **MLSecOps 参考模型与实践指南**（第 5、7、8、11、12、16 章及附录 E）的零开销辅助脚本与测试套件。

| 脚本 / 套件 | 用途 | 关键参数 / 用法 |
|---|---|---|
| [`ai_security_scan.py`](ai_security_scan.py) | 快速、零依赖（仅使用 `stdlib`）的 O(header)/O(N) 静态扫描器，面向 MCP 配置/清单、ML 模型制品以及 `in-toto` v1 / DSSE 证据包封装 | `--mcp`、`--model`、`--pins`、`--emit-pins`、`--emit-intoto`、`--emit-dsse`、`--json`、`--fail-on {CRITICAL,HIGH,MEDIUM,NEVER}` |
| [`eval_benchmark.py`](eval_benchmark.py) | 可复现的受控基准测试，跨确定性对抗 CVE 级夹具及良性/多语言夹具测量扫描器的召回率/真正率（Recall/TPR）、误报率（FPR）、延迟（`ms`）以及 Conftest 策略准确率 | `--conftest-bin PATH`、`--json`（另见 [`references/EVALUATION-BENCHMARK.md`](../references/zh/EVALUATION-BENCHMARK.md)） |
| [`verify_repo.py`](verify_repo.py) | 端到端 QA 套件（工作流 YAML、BOM/版本同步、严格的 Draft 2020-12 证据包与 `in-toto` v1 JSON Schema 验证、章节 YAML/JSON/Mermaid 一致性、发布清单覆盖率、Python `unittest` + 受控基准门禁、扫描器冒烟检查、Conftest 验证/夹具、单遍 `site/` HTML 审计） | `--require-conftest`、`--conftest-bin PATH`、`--with-mkdocs` |
| [`generate_release_manifest.py`](generate_release_manifest.py) | 针对仓库内容、Schema、策略、脚本、测试、工作流与 `.github/seo/` 生成并验证发布文件 `SHA256SUMS` | `-o SHA256SUMS`、`--verify SHA256SUMS` |
| [`build-docx.py`](build-docx.py) | 通过 Pandoc 与 Playwright 将多语言手册（`EN`、`FA` RTL、`ZH`）编译为 `dist/MLSecOps-Reference-Model-v{version}{,-fa,-zh}.{docx,pdf}` | `--lang {en,fa,zh,all}`、`--pdf`、`--render-mermaid`、`--reference`、`--output`、`--skip-validate` |
| [`mermaid_to_png.py`](mermaid_to_png.py) | 将 `assets/diagrams/source/*.mmd` 渲染为 PNG 回退图像 | `--force`、`--quiet`、`--keep-temp` |
| [`restore_mermaid_fences.py`](restore_mermaid_fences.py) | 从 `.mmd` 源文件恢复章节中的内联 Mermaid 代码块 | 参见脚本头部注释 |
| `gen_example_{a..d}*.py` | 重新生成手工绘制的附录 E.7 SVG 架构/流程图 | `python scripts/gen_example_c_svgs.py --png` |
| [`tests/test_ai_security_scan.py`](../tests/test_ai_security_scan.py) | 针对扫描器绕过、多格式混载（polyglot）、VM 反汇编、SSTI、ONNX varint、SSRF 与 CLI 行为的有针对性、非冗余单元测试 | `python -m unittest discover -s tests` |

---

## `ai_security_scan.py` 检测覆盖范围

专为安全检查数 GB 级制品而设计，无需运行 `pickle.loads` 或执行 `stdio` MCP 命令：

### MCP 清单与配置（`--mcp`、`--pins`）

| 规则 ID | 严重级别 | 检测内容 |
|---|---|---|
| `MCP-UNI-01` | CRITICAL | 不可见 Unicode 标签（`U+E0000..U+E007F`）、双向文本（Bidi）覆盖/隔离字符或零宽字符（明确保留合法的波斯语/阿拉伯语 `ZWNJ` `U+200C` 与 `ZWJ` `U+200D`） |
| `MCP-POISON-01` | CRITICAL | 工具投毒指令、HTML 注释走私、NFKC 同形字/不可见字符拆分关键字，或凭据外泄路径（`~/.ssh`、`/var/run/secrets/kubernetes.io/serviceaccount/token` 等） |
| `MCP-SEC-01` | CRITICAL | 内联 API/令牌字面量（`sk-`、`hf_`、`ghp_`、`github_pat_`、`glpat-`、`xox*-`、`AKIA`/`ASIA`）与 URL `user:pass@` 凭据（对哈希固定字段予以严格豁免） |
| `MCP-SSRF-01` | CRITICAL | 云元数据 SSRF（`169.254.169.254`、`169.254.170.2`、`100.100.100.200`、`metadata.google.internal`、`metadata.azure.internal`、`fd00:ec2::254`，包括十进制/八进制/十六进制/IPv6 映射编码） |
| `MCP-TLS-01` | HIGH | 明文远程 `http://` / `ws://` 端点（允许 `localhost` / `127.0.0.1` / `[::1]`） |
| `MCP-EXEC-01` | CRITICAL | `stdio` 命令/参数中的 Shell 包装器（`sh -c`、`bash -c`、`pwsh -enc`）或 Shell 元字符 |
| `MCP09-SHADOW-01` | HIGH | 跨 `mcpServers` 与 VS Code `servers` 中未固定版本或缺少 `@sha256:` 的 `npx`、`uvx`、`bunx`、`pnpx`、`pipx run`、`uv tool run` 或 `docker`/`podman run` |
| `MCP09-SHADOW-02` | HIGH | 跨 `mcpServers` + `servers` 中为空、重复或存在大小写/空白字符/NFKC 同形字冲突的服务器名称 |
| `MCP-SAMP-01` | HIGH | 开启 `samplingEnabled: true` 但未开启 `samplingBudgetCapped: true` |
| `MCP-AUTHZ-01` | HIGH | 通配符 `autoApprove: ["*"]` / `alwaysAllow: ["*"]` 或 `dangerouslySkipPermissions: true` |
| `MCP-REF-01` | CRITICAL | 在 `inputSchema`、`outputSchema` 或 `requestedSchema` 中出现的远程 `http(s)://` / `ftp://` JSON Schema `$ref` URI（`AISVS C10.4.14` SSRF/Schema 投毒） |
| `MCP-SCHEMADEPTH-01` | HIGH | 嵌套过深（`depth > 16`）或体积过大（`> 200` 个键）的 MCP JSON Schema 对象导致解析器 DoS 风险（`AISVS C10.4.13`） |
| `MCP-ELICIT-01` | HIGH | 在 MCP Elicitation `requestedSchema` 表单中包含凭据、密钥、API Key 或支付卡属性字段（`AISVS C10.4.18`） |
| `MCP09-UNPINNED-01` / `MCP-RUGPULL-01` | CRITICAL | 服务器未包含在已固定的 `mcpSchemaHashes` 中，或规范 SHA-256 `tools/list` 摘要发生漂移（同时支持 MCP 清单与证据包 `runtimeAgentConfig.mcpTools`） |

### 模型序列化与头部完整性（`--model`）

| 规则 ID | 严重级别 | 检测内容 |
|---|---|---|
| `MODEL-SYMLINK-01` | HIGH | 符号链接形式的模型制品路径 |
| `MODEL-SPOOF-01` | CRITICAL | 包含 Pickle 或 ZIP 多格式混载（polyglot）字节的 `.safetensors` / `.gguf` / `.onnx` 文件 |
| `MODEL-PKL-01` / `MODEL-PKL-02` / `MODEL-PKL-LEGACY` | CRITICAL / HIGH | 抽象 VM 栈+备忘录（stack+memo）`pickletools` Protocol `0–5` 反汇编，捕获 `GLOBAL`/`INST`/`STACK_GLOBAL`、`MEMOIZE`/`BINGET`/`BINUNICODE8` 混淆、`asyncio`/`marshal`/`runpy`/`ctypes`（`CVE-2025-10157` 类），以及 ZIP 内伪装的无扩展名 pickle |
| `MODEL-NPY-OBJ` | HIGH | 触发 `pickle` 反序列化的 NumPy `.npy` 对象数据类型（`|O`）（`CVE-2019-6446` 类） |
| `MODEL-ZIP-01` / `-02` / `-03` / `-04` / `BAD` | CRITICAL / HIGH | CRC-32 异常（`CVE-2025-10156`）、ZIP 路径遍历、加密成员、本地与中央目录文件名欺骗（`CVE-2025-1945`），以及带逐成员 `ZIP_STORED` 回退的损坏 ZIP |
| `MODEL-CODE-01` / `MODEL-KERAS-LAMBDA` | CRITICAL / HIGH | TorchScript `.py` 中的不安全 `os.system`/`subprocess`/`exec`/`eval` 与 `config.json` 中的 Keras `Lambda` 层 |
| `MODEL-HF-AUTOMAP` / `MODEL-SSTI-01` / `MODEL-JSON-BAD` | CRITICAL / HIGH | HuggingFace `config.json` `auto_map` 钩子、Jinja2 `chat_template` SSTI（包括 `|attr()` 绕过）以及格式错误的 JSON 元数据 |
| `MODEL-ST-01` / `-02` / `-03` / `MODEL-ST-META` | CRITICAL / HIGH | 截断/损坏的 Safetensors 头部、越界或重叠的张量 `data_offsets` 以及被投毒的 `__metadata__` |
| `MODEL-GGUF-01` / `-02` / `MODEL-GGUF-SSTI` | CRITICAL / HIGH | 错误的魔数/版本/计数溢出，以及超出 64 KB 的有界二进制 KV 头部遍历以检测 `tokenizer.chat_template` Jinja2 SSTI（`CVE-2024-34359` 类） |
| `MODEL-ONNX-TRAV` | CRITICAL | 针对 `external_data.location` 路径遍历（`CVE-2024-5187` 类）的 varint 安全 protobuf + 尾部切片扫描 |

### 示例

```bash
# Pin tools/list hashes for an MCP config
python scripts/ai_security_scan.py --emit-pins path/to/mcp.json

# Scan MCP manifests against pinned Evidence Pack hashes and audit model files
python scripts/ai_security_scan.py \
  --mcp path/to/mcp.json \
  --pins schemas/examples/evidence-pack.example.json \
  --model path/to/models/ \
  --json --fail-on HIGH
```
