# نمونه‌های سیاست به‌عنوان کد (OPA / Conftest)

این نمونه‌های اجرایی کنترل‌های تشریح‌شده در فصل‌های ۳، ۴، ۵، ۶، ۷، ۸، ۱۰، ۱۲ و ۱۶ را به‌صورت کد پیاده‌سازی می‌کنند.

| فایل | هدف |
|---|---|
| [`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) | سیاست پذیرش بسته شواهد (`package main`): اعمال گیت‌های مسدودکننده (`CP4`/`CP7`/`CP8`، شاخص عددی `agentMisalignmentScore <= 0.15` و `redTeamPhasesCompleted >= 4`)، پیوند هش `SHA-256` بین `CP8↔CP9`، اعتبارسنجی `SHA-256` مؤلفه‌های `CycloneDX` و رد هش‌های ضعیف (`MD5`/`SHA-1`)، `aisbom:unreadable`، اسکن `PII` و ابطال پشتیبان در `dataProvenance`، `localRunnerConfig` (`E.1.7`)، `runtimeTelemetry.rawPromptLoggingDisabled`، قفل‌کردن هش، تشخیص تغییر اسکیما (`Rug Pull`)، نام‌های تکراری یا مشابه، انتقال بدون رمزنگاری و `SSRF` در `MCP09`، کنترل‌های `OWASP` شامل `ASI02`/`ASI03`/`ASI06`/`ASI07`/`ASI08` (`delegationDepthMax <= 4`)، نمونه‌برداری سقف‌دار `MCP` و ایزوله‌سازی کش `KV` |
| [`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego) | تست‌های واحد مستقل `Rego` برای پوشش موارد مجاز، موارد رد و حالت‌های مرزی `fail-closed` (`conftest verify`) |
| [`k8s/`](k8s-README.md) | مقاوم‌سازی بار کاری استنتاج و `Service` کوبرنتیز (`package mlsecops.k8s` — ایمیج‌های قفل‌شده با هش `@sha256:`، منع `--trust-remote-code` و مسیر پرخطر `--allowed-local-media-path`، منع اسرار (`Secrets`) درون‌خطی در `env` و `CLI`، احراز هویت `vLLM`، رد `host*`/`hostPort`/`LoadBalancer`/`NodePort`/`externalIPs`، استاندارد `PSS restricted` شامل `runAsNonRoot` + `seccompProfile` + `procMount` غیر از `Unmasked` + `capabilities.drop: ["ALL"]` + `readOnlyRootFilesystem` + `resources.limits.memory` + `automountServiceAccountToken: false`) |
| [`witness/`](witness-README.md) | سیاست جمع‌آوری گام **Witness** (`in-toto/witness`) و **Archivista** (`in-toto/archivista`) (`mlsecops-witness-policy.json` با ماژول‌های `OPA Rego` کدگذاری‌شده با `Base64` برای بررسی فضای کاری تمیز `git` و کد خروج صفر در `command-run`) |
| [`testdata/`](../testdata/evidence-pack.fail-digest.json) | تست‌کیس‌های منفی بسته شواهد ([`evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json)، [`evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)) |

## اجرای محلی

```bash
# Run all Rego unit tests across policies/ and policies/k8s/
conftest verify --policy policies

# Evaluate Evidence Packs
conftest test --policy policies schemas/examples/evidence-pack.example.json
conftest test --policy policies schemas/examples/evidence-pack.managed-api.example.json
conftest test --policy policies policies/testdata/evidence-pack.fail-digest.json
conftest test --policy policies policies/testdata/evidence-pack.fail-unpinned-mcp.json

# Evaluate Kubernetes inference manifests
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-fail.yaml

# Companion static scanner (MCP manifests/pins + header-first Pickle/ZIP/Safetensors/GGUF/ONNX/NumPy checks)
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/weights/
```

> فایل `cp8_cp9_admission.rego` از `package main` پیش‌فرض `Conftest` استفاده می‌کند تا دستور `conftest test --policy policies ...` قواعد را بدون فلگ فضای نام اضافی اجرا کند؛ اما `policies/k8s/` از `package mlsecops.k8s` استفاده می‌کند تا بررسی‌های بسته شواهد و مانیفست‌های کوبرنتیز با هم تداخل نداشته باشند.

بررسی بسته شواهد را پیش از ارتقای فایل مدل یا خروجی بیلد در `CI` فعال کنید و آن را با کنترل‌های پذیرش کوبرنتیز (`Kyverno`/`policies/k8s/`، `OPA Gatekeeper` یا `Conftest` در پایپ‌لاین استقرار) ترکیب کنید تا **CP 9** یک **گیت سخت‌گیرانه ذخیره‌سازی/استقرار** باشد. برای آشنایی با شناسه‌های قواعد و گزینه‌های `CLI` به [README اسکریپت‌های همراه](../../scripts/README.fa.md) مراجعه کنید.

این سیاست‌ها **نمونه‌های مرجع** هستند؛ آستانه‌ها و نام فیلدها را با ابزار تولید بسته شواهد خود هماهنگ کنید.
