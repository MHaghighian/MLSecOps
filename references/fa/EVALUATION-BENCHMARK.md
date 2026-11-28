# بنچمارک ارزیابی کنترل‌شده

مجموعه ارزیابی تکرارپذیر و خودکفا ([`scripts/eval_benchmark.py`](../../scripts/eval_benchmark.py)) که نرخ یادآوری تشخیص (detection recall)، نرخ مثبت کاذب (FPR)، تأخیر اجرا و دقت سیاست پذیرش را در برابر نمونه‌های آزمایشی قطعیِ الگوهای CVE خصمانه و موارد لبه مجاز/چندزبانه اندازه‌گیری می‌کند.

> **مرز روش‌شناختی صادقانه:** این بنچمارک نمونه‌های مصنوعی و کنترل‌شده از کلاس‌های CVE باینری/JSON/YAML را ارزیابی می‌کند که بر پایه مکانیک‌های آسیب‌پذیری مستندشده و موارد لبه مجازِ چالش‌برانگیز در داخل مخزن ساخته شده‌اند. این بنچمارک **ادعا نمی‌کند** که نماینده تله‌متری طولی تولیدی در چندین سازمان در استقرارهای سازمانی است. از آن به عنوان یک دروازه رگرسیون سریع و قطعی در کنار اسکنرهای تخصصی محیط تولید (`ModelScan`، `Garak`، `Promptfoo`، `Kyverno`) استفاده کنید.

---

## خلاصه معیارها (اندازه‌گیری‌شده به‌صورت محلی)

دستور اجراشده:

```bash
python scripts/eval_benchmark.py --conftest-bin <conftest_0.71.1> --json
```

| معیار | مقدار | یادداشت‌ها |
|---|---:|---|
| **تعداد کل موارد ارزیابی اسکنر** | **16** | `11` خصمانه (`8` سریال‌سازی مدل + `3` MCP) + `5` مجاز/چندزبانه |
| **مثبت واقعی (TP) / منفی کاذب (FN)** | **11 / 0** | `Recall (TPR) = 1.000 (100.0%)` |
| **مثبت کاذب (FP) / منفی واقعی (TN)** | **0 / 5** | `False Positive Rate (FPR) = 0.000 (0.0%)` |
| **میانه تأخیر اسکن هر آرتیفکت** | **0.909 ms** | `max = 8.115 ms` (فقط کتابخانه `std`، جریان کراندار/O(header)) |
| **دقت سیاست پذیرش Conftest** | **7 / 7 (100.0%)** | ارزیابی‌شده روی `schemas/examples/` و `policies/testdata/` (`Conftest 0.71.1`) |

---

## تفکیک موردبه‌مورد (`ai_security_scan.py`)

| شناسه مورد | دسته | پرچم مورد انتظار | تشخیص‌داده‌شده | قواعد منطبق | تأخیر (ms) | کلاس آسیب‌پذیری / مورد لبه مجاز |
|---|---|:---:|:---:|---|---:|---|
| `pkl_memo_asyncio_cve_2025_10157` | `model` | True | True | `MODEL-PKL-01` | 0.892 | دور زدن فراخوانی `asyncio` ردیابی‌شده در پشته با `MEMOIZE` + `BINGET` (کلاس `CVE-2025-10157`) |
| `safetensors_pickle_spoof` | `model` | True | True | `MODEL-PKL-01`, `MODEL-SPOOF-01` | 0.819 | بار داده Pickle پنهان‌شده با پسوند `.safetensors` |
| `zip_polyglot_crc_lfh_cve_2025_1945` | `model` | True | True | `MODEL-PKL-02`, `MODEL-ZIP-01`, `MODEL-ZIP-04`, `MODEL-ZIP-BAD` | 1.864 | عدم تطابق نام فایل Local-vs-Central در Zip + ناهنجاری CRC (کلاس `CVE-2025-1945` / `CVE-2025-10156`) |
| `gguf_past_64kb_attr_ssti_cve_2024_34359` | `model` | True | True | `MODEL-GGUF-SSTI` | 2.699 | SSTI مبتنی بر `\|attr()` در `tokenizer.chat_template` قالب Jinja2 فایل GGUF فراتر از ۶۴ کیلوبایت (کلاس `CVE-2024-34359`) |
| `onnx_varint_traversal_cve_2024_5187` | `model` | True | True | `MODEL-ONNX-TRAV` | 1.026 | پیمایش مسیر `external_data.location` در ONNX (کلاس `CVE-2024-5187`) |
| `safetensors_offset_overlap` | `model` | True | True | `MODEL-ST-03` | 0.742 | هم‌پوشانی `data_offsets` در Safetensors و خرابی تانسور |
| `npy_object_pickle_cve_2019_6446` | `model` | True | True | `MODEL-NPY-OBJ` | 0.909 | نوع داده شیء `|O` در فایل `.npy` NumPy که بارگذاری ضمنی pickle را فعال می‌کند (کلاس `CVE-2019-6446`) |
| `hf_auto_map_remote_code` | `model` | True | True | `MODEL-HF-AUTOMAP` | 0.862 | قلاب کد از راه دور `auto_map` در `config.json` هاگینگ‌فیس |
| `mcp_unicode_nfkc_comment_poison` | `mcp` | True | True | `MCP-POISON-01`, `MCP-UNI-01` | 0.079 | قاچاق برچسب یونیکد (`U+E0000`) + مسموم‌سازی پنهان ابزار در NFKC/کامنت HTML |
| `mcp_ssrf_decimal_shadow_wildcard` | `mcp` | True | True | `MCP-AUTHZ-01`, `MCP-SSRF-01`, `MCP-TLS-01`, `MCP09-SHADOW-01`, `MCP09-SHADOW-02` | 0.125 | SSRF با IP ده‌دهی `2852039166` + نشانی متنی بدون رمزگذاری + `npx` تثبیت‌نشده + نام تصادمی + تأیید خودکار `*` |
| `mcp_rugpull_schema_drift` | `mcp` | True | True | `MCP-RUGPULL-01` | 0.036 | عدم تطابق SHA-256 طرح‌واره متعارف `tools/list` (راگ‌پول `MCP09`) |
| `benign_streamed_zip_and_dict_pkl` | `model` | False | False | `—` | 8.115 | فایل zip چک‌پوینت ۵ مگابایتی جریان‌یافته مجاز PyTorch حاوی وزن‌های دیکشنری اولیه |
| `benign_32k_vocab_gguf` | `model` | False | False | `—` | 6.824 | هدر GGUF مجاز با `32,000` آیتم آرایه واژگان |
| `benign_64mb_sparse_safetensors` | `model` | False | False | `—` | 2.208 | هدر Safetensors تنک بزرگ که کران‌های بافر ۶۴ مگابایتی را به‌طور معتبر اعلام می‌کند |
| `benign_jinja_chat_template` | `model` | False | False | `—` | 2.555 | `chat_template` استاندارد و تمیز Jinja2 به سبک Llama بدون گجت‌های SSTI |
| `benign_persian_zwnj_and_pinned_ipv6` | `mcp` | False | False | `—` | 0.284 | توصیف مجاز با نیم‌فاصله فارسی (`U+200C`) + سرور MCP محلی تثبیت‌شده روی `[::1]` |

---

## بازتولید محلی و در CI

`scripts/verify_repo.py` بنچمارک اسکنر را به‌صورت خودکار در هر اجرای CI اجرا می‌کند (`python scripts/verify_repo.py --require-conftest --with-mkdocs`) و تضمین می‌کند که هرگونه افت در نرخ یادآوری، نقض کران‌های تأخیر، یا مثبت کاذب روی موارد مجاز، بیلد را بلافاصله متوقف کند.

برای نحوه اعمال سطوح پروفایل انطباق `MLS-*` و دسته‌های `AISVS` مربوط به OWASP توسط این قواعد، [`STANDARDS-ALIGNMENT.md`](STANDARDS-ALIGNMENT.md) را ببینید.
