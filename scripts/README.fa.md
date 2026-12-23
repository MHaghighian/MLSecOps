# اسکریپت‌های همراه و ابزارهای راستی‌آزمایی

اسکریپت‌های کمکی و تست‌های سبک (بدون سربار اضافه) برای پشتیبانی از **مدل مرجع و راهنمای عملی MLSecOps** (فصل‌های ۵، ۷، ۸، ۱۱، ۱۲، ۱۶ و پیوست E).

| اسکریپت / مجموعه | هدف | فلگ‌ها / کاربرد کلیدی |
|---|---|---|
| [`ai_security_scan.py`](ai_security_scan.py) | اسکنر ایستا، سریع و بدون وابستگی (فقط `stdlib`) با پیچیدگی O(header)/O(N) برای پیکربندی‌ها و مانیفست‌های MCP، آرتیفکت‌های مدل ML و بسته‌بندی `in-toto` v1 / DSSE برای بسته شواهد | `--mcp`، `--model`، `--pins`، `--emit-pins`، `--emit-intoto`، `--emit-dsse`، `--json`، `--fail-on {CRITICAL,HIGH,MEDIUM,NEVER}` |
| [`eval_benchmark.py`](eval_benchmark.py) | بنچمارک کنترل‌شده و تکرارپذیر برای سنجش نرخ شناسایی (`Recall/TPR`)، نرخ مثبت کاذب (`FPR`)، تأخیر (`ms`) و دقت سیاست Conftest روی سناریوهای آزمایشی قطعی (Fixtures) الگوهای CVE خصمانه و نمونه‌های مجاز/چندزبانه | `--conftest-bin PATH`، `--json` (همچنین ببینید [`references/EVALUATION-BENCHMARK.md`](../references/fa/EVALUATION-BENCHMARK.md)) |
| [`verify_repo.py`](verify_repo.py) | مجموعه تست کیفیت (QA) سرتاسری (YAML ورکفلوها، همگام‌سازی BOM/نسخه، اعتبارسنجی سخت‌گیرانه JSON Schema Draft 2020-12 برای بسته شواهد و `in-toto` v1، هم‌ترازی YAML/JSON/Mermaid فصل‌ها، پوشش مانیفست انتشار، آزمون `unittest` پایتون + گیت بنچمارک کنترل‌شده، تست دودی اسکنر، verify/fixtures در Conftest، ممیزی تک‌مرحله‌ای HTML در `site/`) | `--require-conftest`، `--conftest-bin PATH`، `--with-mkdocs` |
| [`generate_release_manifest.py`](generate_release_manifest.py) | تولید و راستی‌آزمایی `SHA256SUMS` انتشار روی محتوای مخزن، اسکیماها، سیاست‌ها، اسکریپت‌ها، تست‌ها، ورکفلوها و `.github/seo/` | `-o SHA256SUMS`، `--verify SHA256SUMS` |
| [`build-docx.py`](build-docx.py) | کامپایل نسخه‌های بومی‌سازی‌شده کتابچه (`EN`، `FA` راست‌به‌چپ، `ZH`) به `dist/MLSecOps-Reference-Model-v{version}{,-fa,-zh}.{docx,pdf}` با Pandoc و Playwright | `--lang {en,fa,zh,all}`، `--pdf`، `--render-mermaid`، `--reference`، `--output`، `--skip-validate` |
| [`mermaid_to_png.py`](mermaid_to_png.py) | رندر `assets/diagrams/source/*.mmd` به تصاویر پشتیبان PNG | `--force`، `--quiet`، `--keep-temp` |
| [`restore_mermaid_fences.py`](restore_mermaid_fences.py) | بازیابی بلوک‌های Mermaid درون فصل‌ها از فایل‌های منبع `.mmd` | هدر اسکریپت را ببینید |
| `gen_example_{a..d}*.py` | بازتولید نمودارهای معماری و جریان SVG دست‌ساز پیوست E.7 | `python scripts/gen_example_c_svgs.py --png` |
| [`tests/test_ai_security_scan.py`](../tests/test_ai_security_scan.py) | تست‌های واحد هدفمند و مستقل برای پوشش دورزدن‌های اسکنر، فایل‌های چندقالبی (Polyglots)، جداسازی VM، SSTI، varintهای ONNX، SSRF و رفتار CLI | `python -m unittest discover -s tests` |

---

## پوشش شناسایی `ai_security_scan.py`

طراحی‌شده برای بازرسی ایمن آرتیفکت‌های چندگیگابایتی بدون اجرای `pickle.loads` یا اجرای دستورات `stdio` در MCP:

### مانیفست‌ها و پیکربندی‌های MCP (`--mcp`، `--pins`)

| شناسه قاعده | شدت | آنچه شناسایی می‌کند |
|---|---|---|
| `MCP-UNI-01` | CRITICAL | تگ‌های نامرئی یونیکد (`U+E0000..U+E007F`)، نویسه‌های تغییر جهت/جداساز Bidi یا نویسه‌های با عرض صفر (به‌صراحت `ZWNJ` با کد `U+200C` و `ZWJ` با کد `U+200D` معتبر فارسی/عربی را حفظ می‌کند) |
| `MCP-POISON-01` | CRITICAL | دستورالعمل‌های مسموم‌سازی ابزار، پنهان‌سازی متن در کامنت HTML، کلیدواژه‌های هم‌شکل (NFKC homoglyphs) یا تکه‌تکه‌شده با نویسه نامرئی، و مسیرهای سرقت اطلاعات احراز هویت (`~/.ssh`، `/var/run/secrets/kubernetes.io/serviceaccount/token` و غیره) |
| `MCP-SEC-01` | CRITICAL | رشته‌های درون‌خطی کلید API/توکن (`sk-`، `hf_`، `ghp_`، `github_pat_`، `glpat-`، `xox*-`، `AKIA`/`ASIA`) و اطلاعات احراز هویت `user:pass@` در URL (فیلدهای هش قفل‌شده را به‌صورت محدود معاف می‌کند) |
| `MCP-SSRF-01` | CRITICAL | SSRF به سرویس متادیتای ابر (`169.254.169.254`، `169.254.170.2`، `100.100.100.200`، `metadata.google.internal`، `metadata.azure.internal`، `fd00:ec2::254`، شامل کدگذاری‌های ده‌دهی، هشت‌تایی، شانزده‌تایی و IPv6 نگاشت‌شده) |
| `MCP-TLS-01` | HIGH | اندپوینت‌های از راه دور رمزنگاری‌نشده `http://` / `ws://` (`localhost` / `127.0.0.1` / `[::1]` مجاز است) |
| `MCP-EXEC-01` | CRITICAL | رپرهای شل (`sh -c`، `bash -c`، `pwsh -enc`) یا کاراکترهای ویژه شل (Metacharacters) در دستورات/آرگومان‌های `stdio` |
| `MCP09-SHADOW-01` | HIGH | دستورات `npx`، `uvx`، `bunx`، `pnpx`، `pipx run` و `uv tool run` قفل‌نشده (Unpinned) یا `docker`/`podman run` بدون `@sha256:` در `mcpServers` و `servers` مربوط به VS Code |
| `MCP09-SHADOW-02` | HIGH | نام‌های سرور خالی، تکراری یا دارای تعارض در حروف بزرگ/کوچک، فاصله‌های اضافی یا نویسه‌های هم‌شکل NFKC در `mcpServers` + `servers` |
| `MCP-SAMP-01` | HIGH | `samplingEnabled: true` بدون `samplingBudgetCapped: true` |
| `MCP-AUTHZ-01` | HIGH | الگوی وایلدکارد `autoApprove: ["*"]` / `alwaysAllow: ["*"]` یا `dangerouslySkipPermissions: true` |
| `MCP-REF-01` | CRITICAL | ارجاع‌های `$ref` از راه دور با `http(s)://` / `ftp://` درون `inputSchema`، `outputSchema` یا `requestedSchema` (SSRF و مسموم‌سازی اسکیما — `AISVS C10.4.14`) |
| `MCP-SCHEMADEPTH-01` | HIGH | اشیای JSON Schema در MCP با تودرتویی بیش از حد (`depth > 16`) یا بسیار بزرگ (`> 200` کلید) با ریسک DoS روی پارسر (`AISVS C10.4.13`) |
| `MCP-ELICIT-01` | HIGH | فیلدهای اطلاعات احراز هویت (Credentials)، اسرار (Secrets)، کلید API یا کارت پرداخت درون `requestedSchema` مربوط به فراخوانی تعاملی MCP Elicitation (`AISVS C10.4.18`) |
| `MCP09-UNPINNED-01` / `MCP-RUGPULL-01` | CRITICAL | نبود سرور در `mcpSchemaHashes` قفل‌شده یا تغییر هش رمزنگاری‌شده استاندارد `SHA-256` در `tools/list` (از هر دو مانیفست MCP و `runtimeAgentConfig.mcpTools` بسته شواهد پشتیبانی می‌کند) |

### سریال‌سازی مدل و یکپارچگی سرآیند (`--model`)

| شناسه قاعده | شدت | آنچه شناسایی می‌کند |
|---|---|---|
| `MODEL-SYMLINK-01` | HIGH | مسیر سیم‌لینک (Symlink) به‌جای فایل واقعی آرتیفکت مدل |
| `MODEL-SPOOF-01` | CRITICAL | فایل `.safetensors` / `.gguf` / `.onnx` حاوی بایت‌های چندقالبی Pickle یا ZIP |
| `MODEL-PKL-01` / `MODEL-PKL-02` / `MODEL-PKL-LEGACY` | CRITICAL / HIGH | جداسازی پشته و حافظه VM انتزاعی `pickletools` در پروتکل `0–5` با شناسایی `GLOBAL`/`INST`/`STACK_GLOBAL`، پنهان‌کاری `MEMOIZE`/`BINGET`/`BINUNICODE8`، `asyncio`/`marshal`/`runpy`/`ctypes` (کلاس `CVE-2025-10157`) به‌علاوه فایل‌های Pickle پنهان و بدون پسوند درون ZIP |
| `MODEL-NPY-OBJ` | HIGH | نوع داده شیء در NumPy `.npy` (`|O`) که باعث سریال‌زدایی (Deserialization) ضمنی `pickle` می‌شود (کلاس `CVE-2019-6446`) |
| `MODEL-ZIP-01` / `-02` / `-03` / `-04` / `BAD` | CRITICAL / HIGH | ناهنجاری‌های CRC-32 (`CVE-2025-10156`)، پیمایش مسیر (Path Traversal) در ZIP، فایل‌های داخلی رمزنگاری‌شده، ناسازگاری نام فایل Local-vs-Central (`CVE-2025-1945`) و ZIPهای خراب با فالبک به `ZIP_STORED` برای هر فایل داخلی |
| `MODEL-CODE-01` / `MODEL-KERAS-LAMBDA` | CRITICAL / HIGH | فراخوانی‌های ناامن `os.system`/`subprocess`/`exec`/`eval` در `.py` مربوط به TorchScript و لایه‌های Keras `Lambda` در `config.json` |
| `MODEL-HF-AUTOMAP` / `MODEL-SSTI-01` / `MODEL-JSON-BAD` | CRITICAL / HIGH | هوک‌های `auto_map` در `config.json` متعلق به HuggingFace، تزریق قالب SSTI در Jinja2 `chat_template` (شامل دورزدن‌های `|attr()`) و متادیتای JSON نامعتبر |
| `MODEL-ST-01` / `-02` / `-03` / `MODEL-ST-META` | CRITICAL / HIGH | هدرهای ناقص یا خراب Safetensors، مقادیر `data_offsets` تانسور خارج از محدوده یا هم‌پوشان و `__metadata__` مسموم‌شده |
| `MODEL-GGUF-01` / `-02` / `MODEL-GGUF-SSTI` | CRITICAL / HIGH | مقدار magic یا نسخه نامعتبر، سرریز شمارنده و پیمایش کران‌دار هدر باینری KV فراتر از 64 KB برای شناسایی SSTI در Jinja2 مربوط به `tokenizer.chat_template` (کلاس `CVE-2024-34359`) |
| `MODEL-ONNX-TRAV` | CRITICAL | اسکن protobuf ایمن در برابر varint و بریدگی انتهای فایل (Truncation) برای تشخیص پیمایش مسیر `external_data.location` (کلاس `CVE-2024-5187`) |

### مثال‌ها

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
