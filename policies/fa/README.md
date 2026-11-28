# نمونه‌های سیاست به‌عنوان کد (OPA / Conftest)

نمونه‌های اجرایی پیاده‌سازی‌کننده کنترل‌های تشریح‌شده در فصل‌های ۳، ۴، ۵، ۶، ۷، ۸، ۱۰، ۱۲ و ۱۶.

| فایل | هدف |
|---|---|
| [`cp8_cp9_admission.rego`](../cp8_cp9_admission.rego) | سیاست پذیرش بسته شواهد (`package main`) اعمال‌کننده دروازه‌های مسدودکننده (`CP4`/`CP7`/`CP8`، شاخص کمی `agentMisalignmentScore <= 0.15` و `redTeamPhasesCompleted >= 4`)، اتصال خلاصه رمزنگاری SHA-256 بین `CP8↔CP9`، اعتبارسنجی SHA-256 مؤلفه‌های CycloneDX و رد درهم‌سازی‌های ضعیف (`MD5`/`SHA-1`)، `aisbom:unreadable`، PII و ابطال پشتیبان در `dataProvenance`، `localRunnerConfig` (`E.1.7`)، `runtimeTelemetry.rawPromptLoggingDisabled`، پین‌کردن/انحراف/نام‌های سایه‌دار/متن آشکار/SSRF در `MCP09`، کنترل‌های OWASP `ASI02`/`ASI03`/`ASI06`/`ASI07`/`ASI08` (`delegationDepthMax <= 4`)، نمونه‌برداری سقف‌دار MCP و ایزوله‌سازی حافظه پنهان KV |
| [`cp8_cp9_admission_test.rego`](../cp8_cp9_admission_test.rego) | آزمون‌های واحد غیرتکراری Rego پوشش‌دهنده موارد مجاز/رد و حالات مرزی fail-closed (`conftest verify`) |
| [`k8s/`](k8s-README.md) | مقاوم‌سازی بار کاری استنتاج و `Service` کوبرنتیز (`package mlsecops.k8s` — ایمیج‌های پین‌شده با خلاصه `@sha256:`، `--trust-remote-code` / مسیر پرخطر `--allowed-local-media-path`، اسرار درون‌خطی env و CLI، احراز هویت `vLLM`، `host*`/`hostPort`/`LoadBalancer`/`NodePort`/`externalIPs`، استاندارد PSS از نوع `restricted` شامل `runAsNonRoot` + `seccompProfile` + `procMount` غیر از `Unmasked` + `capabilities.drop: ["ALL"]` + `readOnlyRootFilesystem` + `resources.limits.memory` + `automountServiceAccountToken: false`) |
| [`witness/`](witness-README.md) | سیاست جمع‌آوری گام **Witness** (`in-toto/witness`) و **Archivista** (`in-toto/archivista`) (`mlsecops-witness-policy.json` با ماژول‌های OPA Rego کدگذاری‌شده به Base64 برای فضای کاری تمیز `git` و کد خروج صفر در `command-run`) |
| [`testdata/`](../testdata/evidence-pack.fail-digest.json) | موارد آزمون منفی بسته شواهد ([`evidence-pack.fail-digest.json`](../testdata/evidence-pack.fail-digest.json)، [`evidence-pack.fail-unpinned-mcp.json`](../testdata/evidence-pack.fail-unpinned-mcp.json)) |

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

> `cp8_cp9_admission.rego` از `package main` پیش‌فرض Conftest استفاده می‌کند تا `conftest test --policy policies ...` قواعد را بدون پرچم‌های فضای نام اضافی ارزیابی کند، در حالی که `policies/k8s/` از `package mlsecops.k8s` استفاده می‌کند تا بررسی‌های بسته شواهد و مانیفست‌های کوبرنتیز هرگز با هم تداخل نداشته باشند.

بررسی بسته شواهد را پیش از ارتقای مصنوع در CI سیم‌کشی کنید، کنترل‌های پذیرش مانیفست/خوشه کوبرنتیز (Kyverno/`policies/k8s/`، OPA Gatekeeper یا Conftest در پایپ‌لاین‌های استقرار) را با آن جفت کنید تا **CP 9** یک **دروازه سخت ذخیره‌سازی/استقرار** باشد و برای شناسه قواعد و گزینه‌های CLI به [README اسکریپت‌های همراه](../../scripts/README.fa.md) مراجعه کنید.

این سیاست‌ها **نمونه‌های مرجع** هستند. آستانه‌ها و نام فیلدها را متناسب با تولیدکننده بسته شواهد خود تنظیم کنید.
