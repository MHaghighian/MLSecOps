# سیاست بار کاری استنتاج کوبرنتیز (OPA / Conftest)

نمونه اجرایی پذیرش کوبرنتیز که کنترل‌های **فصل‌های ۳، ۵، ۱۶** و **پیوست E.7.3** را روی `Pod`، `Deployment`، `StatefulSet`، `DaemonSet`، `Job`، `CronJob` و `Service` اعمال می‌کند.

این سیاست از فضای نام `package mlsecops.k8s` استفاده می‌کند تا هنگام بارگذاری بازگشتی `policies/` توسط `Conftest`، بررسی‌های بسته شواهد (`package main`) و بررسی‌های مانیفست کوبرنتیز هرگز با هم تداخل نکنند.

- سیاست: [`inference_workload.rego`](../k8s/inference_workload.rego) · تست‌های واحد: [`inference_workload_test.rego`](../k8s/inference_workload_test.rego)
- تست‌کیس‌ها: [`testdata/inference-pass.yaml`](../k8s/testdata/inference-pass.yaml) · [`testdata/inference-fail.yaml`](../k8s/testdata/inference-fail.yaml)

## کنترل‌های اعمال‌شده

| حوزه | قواعد اعمال‌شده (`deny`) |
|---|---|
| **ایمیج‌های تغییرناپذیر (`CP 9`)** | تمام `containers` و `initContainers` باید ایمیج‌ها را با هش `@sha256:<64-hex>` قفل کنند (`:latest` و تگ‌های قابل تغییر رد می‌شوند) |
| **بارگذاری مدل و بهداشت اسرار (`Ch.5/16`)** | منع فلگ‌های `CLI` مانند `--trust-remote-code` و متغیرهای محیطی `TRUST_REMOTE_CODE`/`HF_HUB_TRUST_REMOTE_CODE`؛ رد مسیرهای ریشه و سیستمی در `--allowed-local-media-path` (`/`, `/etc`, `/root`, `/var`, `/home`) به‌عنوان بردار `LFI`؛ مسدودسازی اسرار (`Secrets`) درون‌خطی در `env` (`HF_TOKEN`, `VLLM_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `AWS_SECRET_ACCESS_KEY`, `*_TOKEN`/`*_SECRET`/`*_API_KEY`/`*_PASSWORD`) و توکن‌های هاردکدشده در `CLI` (`sk-`, `hf_`, `ghp_`, `glpat-`, `xox*-`, `AKIA`/`ASIA`) |
| **احراز هویت استنتاج و سطح دسترسی شبکه (`Ch.16`)** | الزام `VLLM_API_KEY` غیرخالی (از طریق `valueFrom` یا مقدار غیرخالی) یا `--api-key` روی کانتینرهای `vllm`؛ رد `hostNetwork`، `hostPID`، `hostIPC`، والیوم‌های `hostPath`، `ports[].hostPort` و `LoadBalancer`/`NodePort` یا `spec.externalIPs` در `Service` (`CVE-2020-8554`) |
| **استانداردهای امنیتی پاد Restricted** | رد `privileged: true` و `procMount: Unmasked`؛ اعمال `allowPrivilegeEscalation: false`، `runAsNonRoot: true` / `UID != 0` در سطح پاد و کانتینر (جلوگیری از بازنویسی در سطح کانتینر یا ارث‌بری `runAsUser: 0` از پاد)، `seccompProfile` از نوع `RuntimeDefault`/`Localhost`، `capabilities.drop: ["ALL"]` (بدون افزودن `capability` اضافه به‌جز `NET_BIND_SERVICE` اختیاری) و `readOnlyRootFilesystem: true` |
| **محدودیت‌های منابع و توکن SA (`Ch.3/16`)** | الزام `resources.limits.memory` در کانتینرهای استنتاج و `automountServiceAccountToken: false` |

## اجرای محلی

```bash
conftest verify --policy policies
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-pass.yaml
conftest test --policy policies/k8s --namespace mlsecops.k8s policies/k8s/testdata/inference-fail.yaml
```

ببینید: [فصل ۱۶ — مرجع استقرار کوبرنتیز](../../chapters-fa/16-kubernetes-deployment-reference.md) و [README سیاست‌ها](README.md).
