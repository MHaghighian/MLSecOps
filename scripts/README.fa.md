# اسکریپت‌های همراه و ابزارهای راستی‌آزمایی

اسکریپت‌های کمکی و آزمون‌های با سربار صفر در پشتیبانی از **مدل مرجع و راهنمای عملی MLSecOps** (فصل‌های ۵، ۷، ۸، ۱۱، ۱۲، ۱۶ و پیوست E).

| اسکریپت / مجموعه | هدف | پرچم‌ها / کاربرد کلیدی |
|---|---|---|
| [`ai_security_scan.py`](ai_security_scan.py) | اسکنر ایستا، سریع و بدون وابستگی (فقط `stdlib`) با پیچیدگی O(header)/O(N) برای پیکربندی‌ها/مانیفست‌های MCP، مصنوعات مدل ML و بسته‌بندی `in-toto` v1 / DSSE برای بسته شواهد | `--mcp`، `--model`، `--pins`، `--emit-pins`، `--emit-intoto`، `--emit-dsse`، `--json`، `--fail-on {CRITICAL,HIGH,MEDIUM,NEVER}` |
| [`eval_benchmark.py`](eval_benchmark.py) | بنچمارک کنترل‌شده و تکرارپذیر برای سنجش Recall/TPR، نرخ مثبت کاذب (FPR)، تأخیر (`ms`) و دقت سیاست Conftest در برابر موارد آزمون قطعی هم‌کلاس CVE خصمانه + موارد خوش‌خیم/چندزبانه | `--conftest-bin PATH`، `--json` (همچنین ببینید [`references/EVALUATION-BENCHMARK.md`](../references/fa/EVALUATION-BENCHMARK.md)) |
| [`verify_repo.py`](verify_repo.py) | مجموعه QA سرتاسری (YAML گردش‌کار، همگام‌سازی BOM/نسخه، اعتبارسنجی سخت‌گیرانه JSON Schema Draft 2020-12 برای بسته شواهد و `in-toto` v1، هم‌ترازی YAML/JSON/Mermaid فصل‌ها، پوشش مانیفست انتشار، آزمون `unittest` پایتون + دروازه بنچمارک کنترل‌شده، بررسی دود اسکنر، verify/fixtures در Conftest، ممیزی تک‌گذره HTML در `site/`) | `--require-conftest`، `--conftest-bin PATH`، `--with-mkdocs` |
| [`generate_release_manifest.py`](generate_release_manifest.py) | تولید و راستی‌آزمایی `SHA256SUMS` انتشار روی محتوای مخزن، طرح‌واره‌ها، سیاست‌ها، اسکریپت‌ها، آزمون‌ها، گردش‌کارها و `.github/seo/` | `-o SHA256SUMS`، `--verify SHA256SUMS` |
| [`build-docx.py`](build-docx.py) | کامپایل نسخه‌های محلی‌شده کتابچه (`EN`، `FA` راست‌به‌چپ، `ZH`) به `dist/MLSecOps-Reference-Model-v{version}{,-fa,-zh}.{docx,pdf}` از طریق Pandoc و Playwright | `--lang {en,fa,zh,all}`، `--pdf`، `--render-mermaid`، `--reference`، `--output`، `--skip-validate` |
| [`mermaid_to_png.py`](mermaid_to_png.py) | رندر `assets/diagrams/source/*.mmd` به تصاویر پشتیبان PNG | `--force`، `--quiet`، `--keep-temp` |
| [`restore_mermaid_fences.py`](restore_mermaid_fences.py) | بازیابی بلوک‌های درون‌خطی Mermaid در فصل‌ها از منابع `.mmd` | سرآیند اسکریپت را ببینید |
| `gen_example_{a..d}*.py` | بازتولید نمودارهای معماری/جریان SVG دست‌ساز پیوست E.7 | `python scripts/gen_example_c_svgs.py --png` |
| [`tests/test_ai_security_scan.py`](../tests/test_ai_security_scan.py) | آزمون‌های واحد هدفمند و غیرتکراری پوشش‌دهنده دورزدن‌های اسکنر، چندریختی‌ها (polyglots)، جداسازی VM، SSTI، varintهای ONNX، SSRF و رفتار CLI | `python -m unittest discover -s tests` |

---

## پوشش شناسایی `ai_security_scan.py`

طراحی‌شده برای بازرسی ایمن مصنوعات چندگیگابایتی بدون اجرای `pickle.loads` یا اجرای دستورات `stdio` در MCP:

### مانیفست‌ها و پیکربندی‌های MCP (`--mcp`، `--pins`)

| شناسه قاعده | شدت | آنچه شناسایی می‌کند |
|---|---|---|
| `MCP-UNI-01` | CRITICAL | برچسب‌های نامرئی یونیکد (`U+E0000..U+E007F`)، بازنویسی‌ها/جداسازهای Bidi یا نویسه‌های با عرض صفر (به‌صراحت `ZWNJ` با کد `U+200C` و `ZWJ` با کد `U+200D` معتبر فارسی/عربی را حفظ می‌کند) |
| `MCP-POISON-01` | CRITICAL | دستورالعمل‌های مسموم‌سازی ابزار، قاچاق در کامنت HTML، کلیدواژه‌های هموگلیف NFKC/تقسیم‌شده با نویسه نامرئی، یا مسیرهای استخراج اعتبارنامه (`~/.ssh`، `/var/run/secrets/kubernetes.io/serviceaccount/token` و غیره) |
| `MCP-SEC-01` | CRITICAL | رشته‌های درون‌خطی API/توکن (`sk-`، `hf_`، `ghp_`، `github_pat_`، `glpat-`، `xox*-`، `AKIA`/`ASIA`) و اعتبارنامه‌های `user:pass@` در URL (به‌طور محدود فیلدهای پین درهم‌سازی را معاف می‌کند) |
| `MCP-SSRF-01` | CRITICAL | SSRF به فراداده ابر (`169.254.169.254`، `169.254.170.2`، `100.100.100.200`، `metadata.google.internal`، `metadata.azure.internal`، `fd00:ec2::254`، از جمله کدگذاری‌های ده‌دهی/هشت‌تایی/شانزده‌تایی/نگاشت‌شده IPv6) |
| `MCP-TLS-01` | HIGH | نقاط پایانی راه‌دور متن آشکار `http://` / `ws://` (`localhost` / `127.0.0.1` / `[::1]` را مجاز می‌داند) |
| `MCP-EXEC-01` | CRITICAL | لفاف‌های پوسته (`sh -c`، `bash -c`، `pwsh -enc`) یا فرانویسه‌های پوسته در دستورات/آرگومان‌های `stdio` |
| `MCP09-SHADOW-01` | HIGH | `npx`، `uvx`، `bunx`، `pnpx`، `pipx run`، `uv tool run` پین‌نشده یا `docker`/`podman run` فاقد `@sha256:` در `mcpServers` و `servers` مربوط به VS Code |
| `MCP09-SHADOW-02` | HIGH | نام‌های سرور خالی، تکراری یا دارای تعارض حروف بزرگ/کوچک، فاصله سفید یا هموگلیف NFKC در `mcpServers` + `servers` |
| `MCP-SAMP-01` | HIGH | `samplingEnabled: true` بدون `samplingBudgetCapped: true` |
| `MCP-AUTHZ-01` | HIGH | الگوی عام `autoApprove: ["*"]` / `alwaysAllow: ["*"]` یا `dangerouslySkipPermissions: true` |
| `MCP-REF-01` | CRITICAL | ارجاع‌های JSON Schema `$ref` از راه دور با `http(s)://` / `ftp://` درون `inputSchema`، `outputSchema` یا `requestedSchema` (SSRF/مسموم‌سازی طرح‌واره `AISVS C10.4.14`) |
| `MCP-SCHEMADEPTH-01` | HIGH | اشیاء JSON Schema در MCP با تودرتویی عمیق (`depth > 16`) یا بیش‌ازحد بزرگ (`> 200` کلید) با ریسک DoS تجزیه‌گر (`AISVS C10.4.13`) |
| `MCP-ELICIT-01` | HIGH | فیلدهای اعتبارنامه، راز، کلید API یا کارت پرداخت درون `requestedSchema` مربوط به فراخوانی MCP Elicitation (`AISVS C10.4.18`) |
| `MCP09-UNPINNED-01` / `MCP-RUGPULL-01` | CRITICAL | غیبت سرور در `mcpSchemaHashes` پین‌شده یا انحراف خلاصه رمزنگاری متعارف SHA-256 در `tools/list` (از هر دو مانیفست MCP و `runtimeAgentConfig.mcpTools` بسته شواهد پشتیبانی می‌کند) |

### سریال‌سازی مدل و یکپارچگی سرآیند (`--model`)

| شناسه قاعده | شدت | آنچه شناسایی می‌کند |
|---|---|---|
| `MODEL-SYMLINK-01` | HIGH | مسیر پیوند نمادین برای مصنوع مدل |
| `MODEL-SPOOF-01` | CRITICAL | فایل `.safetensors` / `.gguf` / `.onnx` حاوی بایت‌های چندریخت Pickle یا ZIP |
| `MODEL-PKL-01` / `MODEL-PKL-02` / `MODEL-PKL-LEGACY` | CRITICAL / HIGH | جداسازی پشته+حافظه VM انتزاعی `pickletools` در پروتکل `0–5` با شناسایی `GLOBAL`/`INST`/`STACK_GLOBAL`، مبهم‌سازی `MEMOIZE`/`BINGET`/`BINUNICODE8`، `asyncio`/`marshal`/`runpy`/`ctypes` (کلاس `CVE-2025-10157`) به‌علاوه پیکل‌های مخفی بدون پسوند درون فایل‌های ZIP |
| `MODEL-NPY-OBJ` | HIGH | نوع داده شیء در NumPy `.npy` (`|O`) که منجر به وارسازی `pickle` می‌شود (کلاس `CVE-2019-6446`) |
| `MODEL-ZIP-01` / `-02` / `-03` / `-04` / `BAD` | CRITICAL / HIGH | ناهنجاری‌های CRC-32 (`CVE-2025-10156`)، پیمایش مسیر ZIP، اعضای رمزنگاری‌شده، جعل نام فایل Local-vs-Central (`CVE-2025-1945`) و ZIPهای خراب با بازگشت به `ZIP_STORED` به ازای هر عضو |
| `MODEL-CODE-01` / `MODEL-KERAS-LAMBDA` | CRITICAL / HIGH | `os.system`/`subprocess`/`exec`/`eval` ناامن در `.py` مربوط به TorchScript و لایه‌های Keras `Lambda` در `config.json` |
| `MODEL-HF-AUTOMAP` / `MODEL-SSTI-01` / `MODEL-JSON-BAD` | CRITICAL / HIGH | قلاب‌های `auto_map` در `config.json` متعلق به HuggingFace، تزریق قالب SSTI در Jinja2 `chat_template` (شامل دورزدن‌های `|attr()`) و فراداده JSON بدشکل |
| `MODEL-ST-01` / `-02` / `-03` / `MODEL-ST-META` | CRITICAL / HIGH | سرآیندهای بریده‌شده/خراب Safetensors، مقادیر `data_offsets` تانسور خارج از محدوده یا هم‌پوشان و `__metadata__` مسموم‌شده |
| `MODEL-GGUF-01` / `-02` / `MODEL-GGUF-SSTI` | CRITICAL / HIGH | عدد جادویی/نسخه نامعتبر/سرریز شمارنده و پیمایش کران‌دار سرآیند باینری KV فراتر از 64 KB برای SSTI در Jinja2 مربوط به `tokenizer.chat_template` (کلاس `CVE-2024-34359`) |
| `MODEL-ONNX-TRAV` | CRITICAL | اسکن protobuf ایمن در برابر varint + برش انتهایی برای پیمایش مسیر `external_data.location` (کلاس `CVE-2024-5187`) |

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
