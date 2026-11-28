# 受控评估基准测试

可复现、独立自洽的评估套件（[`scripts/eval_benchmark.py`](../../scripts/eval_benchmark.py)），用于在确定性的对抗性 CVE 模式夹具（fixtures）与良性/多语言边界用例上测量检测召回率（recall）、误报率（FPR）、执行延迟以及准入策略准确率。

> **诚实的方法论边界：** 本基准测试评估的是仓库内部基于已公开漏洞机制构建的受控、合成 CVE 级别二进制/JSON/YAML 夹具以及棘手的良性边界用例。它**并不**声称代表跨企业生产部署的纵向多组织生产遥测数据。请将其作为快速、确定性的回归门禁，与专用生产扫描器（`ModelScan`、`Garak`、`Promptfoo`、`Kyverno`）配合使用。

---

## 汇总指标（本地实测）

执行命令：

```bash
python scripts/eval_benchmark.py --conftest-bin <conftest_0.71.1> --json
```

| 指标 | 数值 | 说明 |
|---|---:|---|
| **扫描器评估用例总数** | **16** | `11` 个对抗性用例（`8` 个模型序列化 + `3` 个 MCP）+ `5` 个良性/多语言用例 |
| **真正例（TP）/ 假负例（FN）** | **11 / 0** | `Recall (TPR) = 1.000 (100.0%)` |
| **假正例（FP）/ 真负例（TN）** | **0 / 5** | `False Positive Rate (FPR) = 0.000 (0.0%)` |
| **单制品扫描中位延迟** | **0.909 ms** | `max = 8.115 ms`（仅使用标准库，O(header)/有界流式扫描） |
| **Conftest 准入策略准确率** | **7 / 7 (100.0%)** | 在 `schemas/examples/` 与 `policies/testdata/` 上评估（`Conftest 0.71.1`） |

---

## 逐用例明细（`ai_security_scan.py`）

| 用例 ID | 类别 | 预期告警 | 已检测 | 匹配规则 | 延迟 (ms) | 漏洞类别 / 良性边界用例 |
|---|---|:---:|:---:|---|---:|---|
| `pkl_memo_asyncio_cve_2025_10157` | `model` | True | True | `MODEL-PKL-01` | 0.892 | `MEMOIZE` + `BINGET` 栈追踪 `asyncio` 调用逃逸（`CVE-2025-10157` 类） |
| `safetensors_pickle_spoof` | `model` | True | True | `MODEL-PKL-01`, `MODEL-SPOOF-01` | 0.819 | 伪装为 `.safetensors` 扩展名的 Pickle 载荷 |
| `zip_polyglot_crc_lfh_cve_2025_1945` | `model` | True | True | `MODEL-PKL-02`, `MODEL-ZIP-01`, `MODEL-ZIP-04`, `MODEL-ZIP-BAD` | 1.864 | Zip 本地文件头与中央目录文件名不匹配 + CRC 异常（`CVE-2025-1945` / `CVE-2025-10156` 类） |
| `gguf_past_64kb_attr_ssti_cve_2024_34359` | `model` | True | True | `MODEL-GGUF-SSTI` | 2.699 | GGUF `tokenizer.chat_template` 超过 64 KB 处的 Jinja2 `\|attr()` SSTI（`CVE-2024-34359` 类） |
| `onnx_varint_traversal_cve_2024_5187` | `model` | True | True | `MODEL-ONNX-TRAV` | 1.026 | ONNX `external_data.location` 路径遍历（`CVE-2024-5187` 类） |
| `safetensors_offset_overlap` | `model` | True | True | `MODEL-ST-03` | 0.742 | Safetensors 重叠的 `data_offsets` 张量损坏 |
| `npy_object_pickle_cve_2019_6446` | `model` | True | True | `MODEL-NPY-OBJ` | 0.909 | NumPy `.npy` `|O` 对象 dtype 触发隐式 pickle 加载（`CVE-2019-6446` 类） |
| `hf_auto_map_remote_code` | `model` | True | True | `MODEL-HF-AUTOMAP` | 0.862 | HuggingFace `config.json` `auto_map` 远程代码钩子 |
| `mcp_unicode_nfkc_comment_poison` | `mcp` | True | True | `MCP-POISON-01`, `MCP-UNI-01` | 0.079 | Unicode Tag 走私（`U+E0000`）+ NFKC/HTML 注释隐藏工具投毒 |
| `mcp_ssrf_decimal_shadow_wildcard` | `mcp` | True | True | `MCP-AUTHZ-01`, `MCP-SSRF-01`, `MCP-TLS-01`, `MCP09-SHADOW-01`, `MCP09-SHADOW-02` | 0.125 | 十进制 IP `2852039166` SSRF + 明文 URL + 未锁定版本的 `npx` + 冲突名称 + `*` 自动批准 |
| `mcp_rugpull_schema_drift` | `mcp` | True | True | `MCP-RUGPULL-01` | 0.036 | 规范化的 `tools/list` schema SHA-256 不匹配（`MCP09` rug pull 攻击） |
| `benign_streamed_zip_and_dict_pkl` | `model` | False | False | `—` | 8.115 | 包含原始字典权重的良性流式 5 MB PyTorch 检查点 zip |
| `benign_32k_vocab_gguf` | `model` | False | False | `—` | 6.824 | 包含 `32,000` 个词表数组项的良性 GGUF 文件头 |
| `benign_64mb_sparse_safetensors` | `model` | False | False | `—` | 2.208 | 合法声明 64 MB 缓冲区边界的大型稀疏 Safetensors 文件头 |
| `benign_jinja_chat_template` | `model` | False | False | `—` | 2.555 | 不含 SSTI 利用链的标准干净 Jinja2 Llama 风格 `chat_template` |
| `benign_persian_zwnj_and_pinned_ipv6` | `mcp` | False | False | `—` | 0.284 | 合法的波斯语 ZWNJ（`U+200C`）描述 + 固定的本地 `[::1]` MCP 服务器 |

---

## 在本地与 CI 中复现

`scripts/verify_repo.py` 会在每次 CI 运行期间自动执行扫描器基准测试（`python scripts/verify_repo.py --require-conftest --with-mkdocs`），确保召回率、延迟边界或良性用例误报方面的任何回归都会立即导致构建失败。

有关这些规则如何强制执行 `MLS-*` 一致性配置文件（Conformance Profile）级别与 OWASP `AISVS` 类别，请参阅 [`STANDARDS-ALIGNMENT.md`](STANDARDS-ALIGNMENT.md)。
