# بنچمارک ارزیابی کنترل‌شده

یک مجموعه ارزیابی تکرارپذیر و مستقل ([`scripts/eval_benchmark.py`](../../scripts/eval_benchmark.py)) که نرخ شناسایی (`Recall`)، نرخ مثبت کاذب (`FPR`)، تأخیر اجرا و دقت سیاست پذیرش را روی سناریوهای آزمایشی (Fixtures) قطعیِ الگوهای `CVE` خصمانه و نمونه‌های مجاز یا چندزبانه می‌سنجد.

> **مرز روش‌شناختی:** این بنچمارک نمونه‌های مصنوعی و کنترل‌شده از کلاس‌های `CVE` در قالب باینری، `JSON` و `YAML` را بررسی می‌کند که بر پایه مکانیسم‌های آسیب‌پذیری مستند و موارد مرزی مجاز ساخته شده‌اند. بنابراین **ادعا نمی‌کند** نماینده کامل تله‌متری بلندمدت محیط تولید (`Production`) در چند سازمان است. از آن به‌عنوان یک گیت رگرسیون سریع و قطعی در کنار اسکنرهای تخصصی محیط تولید (`ModelScan`، `Garak`، `Promptfoo`، `Kyverno`) استفاده کنید.

---

## خلاصه معیارها (اندازه‌گیری‌شده به‌صورت محلی)

دستور اجراشده:

```bash
python scripts/eval_benchmark.py --conftest-bin <conftest_0.71.1> --json
```

| معیار | مقدار | یادداشت‌ها |
|---|---:|---|
| **تعداد کل موارد ارزیابی اسکنر** | **18** | `12` خصمانه (`8` سریال‌سازی مدل + `4` `MCP`) + `6` مجاز/چندزبانه |
| **مثبت واقعی (TP) / منفی کاذب (FN)** | **12 / 0** | `Recall (TPR) = 1.000 (100.0%)` |
| **مثبت کاذب (FP) / منفی واقعی (TN)** | **0 / 6** | `False Positive Rate (FPR) = 0.000 (0.0%)` |
| **میانه تأخیر اسکن هر فایل** | **1.438 ms** | `max = 11.830 ms` (فقط کتابخانه `std`، اسکن جریانی کراندار / O(header)) |
| **دقت سیاست پذیرش Conftest** | **7 / 7 (100.0%)** | ارزیابی‌شده روی `schemas/examples/` و `policies/testdata/` (`Conftest 0.71.1`) |

---

## تفکیک موردبه‌مورد (`ai_security_scan.py`)

| شناسه مورد | دسته | انتظار تشخیص | تشخیص‌داده‌شده | قواعد منطبق | تأخیر (ms) | کلاس آسیب‌پذیری / مورد مرزی مجاز |
|---|---|:---:|:---:|---|---:|---|
| `pkl_memo_asyncio_cve_2025_10157` | `model` | True | True | `MODEL-PKL-01` | 0.716 | دور زدن فراخوانی `asyncio` ردیابی‌شده در پشته با `MEMOIZE` + `BINGET` (کلاس `CVE-2025-10157`) |
| `safetensors_pickle_spoof` | `model` | True | True | `MODEL-PKL-01`, `MODEL-SPOOF-01` | 0.518 | پیلود `Pickle` پنهان‌شده با پسوند `.safetensors` |
| `zip_polyglot_crc_lfh_cve_2025_1945` | `model` | True | True | `MODEL-PKL-02`, `MODEL-ZIP-01`, `MODEL-ZIP-04`, `MODEL-ZIP-BAD` | 3.906 | ناسازگاری نام فایل `Local-vs-Central` در `Zip` همراه با ناهنجاری `CRC` (کلاس `CVE-2025-1945` / `CVE-2025-10156`) |
| `gguf_past_64kb_attr_ssti_cve_2024_34359` | `model` | True | True | `MODEL-GGUF-SSTI` | 3.377 | آسیب‌پذیری `SSTI` مبتنی بر `\|attr()` در `tokenizer.chat_template` قالب `Jinja2` فایل `GGUF` فراتر از ۶۴ کیلوبایت (کلاس `CVE-2024-34359`) |
| `onnx_varint_traversal_cve_2024_5187` | `model` | True | True | `MODEL-ONNX-TRAV` | 1.438 | پیمایش مسیر در `external_data.location` فایل `ONNX` (کلاس `CVE-2024-5187`) |
| `safetensors_offset_overlap` | `model` | True | True | `MODEL-ST-03` | 3.312 | هم‌پوشانی `data_offsets` در `Safetensors` و خرابی تانسور |
| `npy_object_pickle_cve_2019_6446` | `model` | True | True | `MODEL-NPY-OBJ` | 2.788 | نوع داده شیء `|O` در فایل `.npy` کتابخانه `NumPy` که بارگذاری ضمنی `pickle` را فعال می‌کند (کلاس `CVE-2019-6446`) |
| `hf_auto_map_remote_code` | `model` | True | True | `MODEL-HF-AUTOMAP` | 0.691 | قلاب اجرای کد از راه دور `auto_map` در `config.json` هاگینگ‌فیس |
| `mcp_unicode_nfkc_comment_poison` | `mcp` | True | True | `MCP-POISON-01`, `MCP-UNI-01` | 0.110 | قاچاق تگ یونیکد (`U+E0000`) و مسموم‌سازی پنهان ابزار با `NFKC` و کامنت `HTML` |
| `mcp_ssrf_decimal_shadow_wildcard` | `mcp` | True | True | `MCP-AUTHZ-01`, `MCP-SSRF-01`, `MCP-TLS-01`, `MCP09-SHADOW-01`, `MCP09-SHADOW-02` | 0.152 | حمله `SSRF` با IP ده‌دهی `2852039166` + آدرس متنی بدون رمزنگاری + `npx` بدون قفل‌کردن نسخه + نام تکراری/مشابه ابزار دیگر + تأیید خودکار `*` |
| `mcp_rugpull_schema_drift` | `mcp` | True | True | `MCP-RUGPULL-01` | 0.041 | عدم تطابق هش `SHA-256` اسکیمای اصلی `tools/list` (تغییر مخفیانه اسکیما پس از نصب / `Rug Pull` در `MCP09`) |
| `mcp_aisvs_schema_ref_depth_elicit` | `mcp` | True | True | `MCP-ELICIT-01`, `MCP-REF-01` | 0.120 | ارجاع از راه دور `HTTP $ref` با ریسک `SSRF` + فیلدهای اطلاعات احراز هویت (`Credentials`) در اسکیمای فراخوانی تعاملی `MCP` (`AISVS C10.4.14`، `C10.4.18`) |
| `benign_streamed_zip_and_dict_pkl` | `model` | False | False | `—` | 11.830 | فایل `zip` چک‌پوینت ۵ مگابایتی جریانی و مجاز `PyTorch` حاوی وزن‌های دیکشنری ساده |
| `benign_32k_vocab_gguf` | `model` | False | False | `—` | 8.164 | هدر `GGUF` مجاز با `32,000` آیتم در آرایه واژگان |
| `benign_64mb_sparse_safetensors` | `model` | False | False | `—` | 2.736 | هدر `Safetensors` تنک بزرگ که کران‌های بافر ۶۴ مگابایتی را به‌درستی تعریف می‌کند |
| `benign_jinja_chat_template` | `model` | False | False | `—` | 3.012 | `chat_template` استاندارد و تمیز `Jinja2` به سبک `Llama` بدون الگوهای `SSTI` |
| `benign_persian_zwnj_and_pinned_ipv6` | `mcp` | False | False | `—` | 0.543 | توصیف مجاز با نیم‌فاصله فارسی (`U+200C`) + سرور `MCP` محلی پین‌شده روی `[::1]` |
| `benign_local_defs_mcp_schema` | `mcp` | False | False | `—` | 0.316 | اسکیمای سالم `tools/list` در `MCP` با ارجاع‌های محلی `#/$defs/ID` بدون `$ref` از راه دور یا اسرار (`Secrets`) |

---

## بازتولید محلی و در CI

اسکریپت `scripts/verify_repo.py` در هر اجرای `CI` بنچمارک اسکنر را به‌صورت خودکار اجرا می‌کند (`python scripts/verify_repo.py --require-conftest --with-mkdocs`) تا هر افتی در نرخ شناسایی (`Recall`)، عبور از سقف تأخیر یا تولید مثبت کاذب روی نمونه‌های مجاز، بلافاصله بیلد را متوقف کند.

برای آشنایی با نحوه اعمال سطوح پروفایل انطباق `MLS-*` و دسته‌های `AISVS` مربوط به `OWASP`، سند [`STANDARDS-ALIGNMENT.md`](STANDARDS-ALIGNMENT.md) را ببینید.
