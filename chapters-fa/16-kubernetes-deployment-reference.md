# فصل ۱۶: مرجع استقرار Kubernetes

## هدف

این فصل **الگوهای مرجع عملیاتی** برای استقرار و مقاوم‌سازی سرویس‌های استنتاج `ML/LLM` روی Kubernetes ارائه می‌دهد و کنترل‌های چندسازمانی (`Multi-tenant`) [فصل ۷](07-llm-rag-security.md) و نقاط تصمیم چرخه عمر [فصل ۶](06-pipeline.md) را با راهکارهای ملموس در سطح کلاستر کامل می‌کند.

> **دامنه:** استنتاج سازمانی مبتنی بر ابر (`vLLM`، `KServe`، `Triton`، `Ray Serve` و دروازه‌های اختصاصی). الگوهای Edge/IoT و پردازنده گرافیکی محرمانه (`TEE`) خارج از دامنه این فصل هستند — برای آن‌ها به مستندات سازنده و چارچوب‌های تخصصی مراجعه کنید.

> **بدون مانیفست همراه کلاستر:** الگوهای Kubernetes در این فصل صرفاً جنبه راهنمای معماری دارند و فایل YAML کلاستر یا Helm Chart در کنارشان ارائه نمی‌شود. زیرساخت به‌صورت کد (`IaC`) را در محیط خودتان بر پایه مراجع رسمی و به‌روز (`vLLM production-stack`، نمونه‌سیاست‌های `Kyverno`، مستندات `KServe`) پیاده‌سازی و **تست** کنید. اسکیماهای JSON قابل پردازش ماشینی `Evidence Pack` در [`schemas/`](../schemas/fa/README.md) و نمونه‌های اجرایی پذیرش (`Admission`) مبتنی بر `OPA/Conftest` در [`policies/`](../policies/fa/README.md) (از جمله امن‌سازی سرویس‌ها و بارهای کاری Kubernetes در [`policies/k8s/`](../policies/fa/k8s-README.md)) قرار دارند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد (Pod) در Kubernetes (`Pod Security Standards`)؛ راهنمای `CNCF security TAG`
- فهرست `OWASP LLM Top 10`: محورهای استقرار و زنجیره تأمین (`LLM03`، `LLM05`)

**راهنمای پیاده‌سازی (همین راهنما)**
- [استقرار بومی ابر و چندسازمانی](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)
- [مدل تصمیم‌گیری انتشار](06-pipeline.md#مدل-تصمیمگیری-انتشار) (فصل ۶)

**نکات عملیاتی و دامنه**
- *چیدمان `Namespace`ها و نام سیاست‌های Kyverno نمونه‌های نمایشی هستند — آن‌ها را با حداقل استاندارد کلاستر خودتان هماهنگ کنید*

## معماری مرجع

```mermaid
flowchart TB
    User[Client / Agent] --> GW[AI Gateway namespace]
    GW --> Inf[ai-inference namespace]
    Inf --> Reg[Signed model registry]
    Kyverno[Kyverno admission] -.-> Inf
    NP[NetworkPolicy default-deny] -.-> Inf
    SOC[SIEM / runtime monitor] --> Inf
    GW --> SOC
```

![](../assets/diagrams/16-kubernetes-deployment-reference_01.png)

*شکل - معماری مرجع لایه‌بندی‌شده برای استنتاج ML/LLM در Kubernetes؛ این نمودار لایه‌های لبه (Edge)، فضای نام (`Namespace`)، پذیرش (`Admission`)، شبکه، سرویس/بار کاری (`Workload`)، زمان اجرا (`Runtime`) و زنجیره تأمین را به اهداف و کنترل‌های امنیتی آن‌ها نگاشت می‌کند.*

| لایه | هدف امنیتی | نمونه کنترل |
|---|---|---|
| لبه (`Edge`) | احراز هویت (`AuthN`)، محدودسازی نرخ (`Rate Limit`)، سیاست پرامپت | دروازه هوش مصنوعی (`AI Gateway`) (فصل ۷) |
| فضای نام (`Namespace`) | محدود کردن شعاع آسیب (`Blast Radius`) | جداسازی `ai-inference`، `ai-gateway` و `ai-training` |
| پذیرش (`Admission`) | مسدود کردن ایمیج‌های امضانشده | Kyverno `verifyImages` / `ImageValidatingPolicy` |
| شبکه | جلوگیری از حرکت جانبی (`Lateral Movement`) | رد پیش‌فرض (`Default-deny`) و فهرست مجاز صریح برای ترافیک خروجی (`Egress Allowlist`) |
| سرویس/بار کاری (`Workload`) | کمترین سطح دسترسی (`Least Privilege`) | حالت `Restricted` در `PSA`، کاربر غیرریشه (`Non-root`)، حذف قابلیت‌ها (`Dropped Caps`)، استخر نودهای `GPU` |
| زمان اجرا (`Runtime`) | کشف حمله | قواعد `Falco`/`Tetragon` برای سوءاستفاده از `GPU` و ماینینگ رمزارز |
| زنجیره تأمین | یکپارچگی مدل | راستی‌آزمایی `Cosign` هنگام استقرار و قفل کردن هش (Hash/Digest) ایمیج‌ها |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد (Pod) در Kubernetes (`Pod Security Standards`)؛ `CNCF security TAG` - مدل دفاع لایه‌بندی‌شده

**راهنمای پیاده‌سازی (همین راهنما)**
- [هدف](#هدف) (همین فصل)
- [استقرار بومی ابر و چندسازمانی](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)

## پیش‌نیازها

| نیازمندی | نکات |
|---|---|
| Kubernetes نسخه `1.25+` | پشتیبانی از `NetworkPolicy` الزامی است |
| `CNI` پشتیبان سیاست شبکه | Calico، Cilium یا معادل آن |
| موتور سیاست‌گذاری | Kyverno یا OPA Gatekeeper |
| ایمیج‌های امضاشده | کلیدهای `Cosign`/`Sigstore` پیکربندی‌شده روی کلاستر |
| اپراتور `GPU` (در صورت نیاز) | NVIDIA GPU Operator یا نودهای (Node) `GPU` مدیریت‌شده ابری |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/) (حداقل استاندارد نسخه `1.25+`)

**راهنمای پیاده‌سازی (همین راهنما)**
- [معماری مرجع](#معماری-مرجع) (همین فصل)

**نکات عملیاتی و دامنه**
- *حداقل نسخه و الزامات CNI صرفاً خط مبنا (Baseline) هستند — آن‌ها را با استاندارد کلاستر تیم پلتفرم خودتان چک کنید*

## جداسازی فضای نام و RBAC

با **آموزش (`Training`)**، **استنتاج (`Inference`)**، **دروازه (`Gateway`)** و **مشاهده‌پذیری (`Observability`)** مثل چهار حوزه اعتماد کاملاً مجزا برخورد کنید. فضای نام‌های استنتاج در محیط عملیاتی باید این ویژگی‌ها را داشته باشند:

- سطح `restricted` را در `Pod Security Admission` (یا معادل سازمانی آن) فعال کنند.
- سرویس‌ها/بارهای کاری را با `ServiceAccount` اختصاصی و **بدون** هیچ دسترسی `cluster-admin` اجرا کنند.
- گزینه `automountServiceAccountToken` را غیرفعال کنند، مگر زمانی که یک سایدکار واقعاً به API کلاستر نیاز داشته باشد.
- محیط‌های **آزمایشی (`Staging`)** و **عملیاتی (`Production`)** را با مسیر رجیستری و کلید امضای جداگانه از هم تفکیک کنند.

**مراجع بالادستی:** [استانداردهای امنیت پاد Kubernetes](https://kubernetes.io/docs/concepts/security/pod-security-standards/)، [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).

| ضدالگو (Anti-pattern) | جایگزین صحیح |
|---|---|
| اجرای همه سرویس‌ها/بارهای کاری ML در فضای نام `default` | فضای نام اختصاصی برای هر مرحله از چرخه عمر |
| دادن دسترسی نوشتن روی `Secret`ها به `SA` استنتاج | `SA` فقط‌خواندنی و مدیریت کلیدها و رمزهای حساس (`Secrets`) با External Secrets Operator |
| دسترسی مشترک `cluster-admin` برای دانشمندان داده | `RBAC` محدود به فضای نام همراه با ممیزی دسترسی اضطراری (`Break-glass`) |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [استانداردهای امنیت پاد Kubernetes](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [استقرار بومی ابر و چندسازمانی](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)

## سیاست شبکه — رد پیش‌فرض (default deny)

پادهای (Pod) استنتاج هوش مصنوعی نباید دسترسی خروجی (`Egress`) باز و نامحدود داشته باشند. به‌ویژه در سرویس‌های ایجنتی (`Agentic`) که ممکن است در زمان اجرا به APIهای بیرونی غیرقابل پیش‌بینی درخواست بزنند، ترکیب **دیدپذیری و فهرست مجاز** بسیار ایمن‌تر از این فرض است که همه مقصدها را از قبل می‌شناسید ([پلی‌بوک استانداردهای امنیت اپلیکیشن درباره ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)).

الگوی پیشنهادی:

1. **رد پیش‌فرض (`Default-deny`)** را روی تمام ترافیک ورودی (`Ingress`) و خروجی (`Egress`) فضای نام استنتاج اعمال کنید.
2. اجازه ترافیک ورودی را **فقط** برای فضای نام یا پادِ (Pod) دارای برچسبِ دروازه هوش مصنوعی (`AI Gateway`) صادر کنید.
3. ترافیک خروجی را صرفاً به مقصدهای مشخص مجاز کنید: `DNS`، دیتابیس برداری داخلی (`Internal Vector DB`)، جمع‌آورنده‌های لاگ و مشاهده‌پذیری، و APIهای بیرونی تأییدشده (ترجیحاً از طریق `Egress Gateway`).
4. همه درخواست‌های خروجی را در دروازه یا پراکسی خروجی لاگ کنید تا در `SOC` قابل همبسته‌سازی باشند (فصل ۱۰).

**مراجع بالادستی:** [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)، [راهنمای سیاست شبکه Cilium](https://docs.cilium.io/en/stable/security/policy/).

اگر از `Service Mesh` استفاده می‌کنید، `NetworkPolicy` را با **سیاست‌های مجوزدهی Istio/Linkerd** (`mTLS` و قواعد لایه `L7`) طبق جدول چندسازمانی فصل ۷ تکمیل کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [راهنمای سیاست شبکه Cilium](https://docs.cilium.io/en/stable/security/policy/)
- [Application Security Standards - پلی‌بوک ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**راهنمای پیاده‌سازی (همین راهنما)**
- [مقاوم‌سازی پیشرفته چندسازمانی](07-llm-rag-security.md#سختسازی-پیشرفته-چندمستاجری) (فصل ۷)
- [یکپارچه‌سازی با SOC](10-monitoring-soc-ir.md#یکپارچهسازی-با-soc) (فصل ۱۰)

## کنترل پذیرش — راستی‌آزمایی ایمیج‌های امضاشده

در فضای نام‌های استنتاج عملیاتی، هیچ ایمیج کانتینر یا مدلی که امضا نشده یا دست‌کاری شده باشد نباید اجازه اجرا (`Schedule`) بگیرد. این کنترل را با **نقطه کنترل ۹ (یکپارچگی و منشأ)** و سیاست ارتقای رجیستری (فصل ۵) هماهنگ کنید.

`Kyverno` می‌تواند امضاهای `cosign` را دقیقاً هنگام پذیرش بررسی کند. رویه‌های زنجیره تأمین `OWASP`/`OpenSSF` در اینجا به دو بخش نگاشت می‌شوند:

- **راستی‌آزمایی امضا** — ایمیج امضاشده با کلید سازمانی یا `GitHub OIDC` بدون کلید (`Keyless`)
- **تأییدیه‌های رمزنگاری‌شده اختیاری (`Attestations`)** — منشأ `SLSA`، `SBOM` با فرمت `CycloneDX`، و نوع سفارشی منشأ مدل (`Model-provenance`)

**مراجع بالادستی:** [Kyverno verifyImages (Sigstore/Cosign)](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/sigstore/)، [کتابخانه سیاست Kyverno — verify-image](https://artifacthub.io/packages/kyverno/kyverno-policies/verify-image).

اگر روی Kyverno نسخه `1.18+` هستید، مهاجرت به [`ImageValidatingPolicy`](https://kyverno.io/docs/policy-types/image-validating-policy/) را بررسی کنید؛ گزارش‌های ممیزی شفاف‌تری می‌دهد و مراحل راستی‌آزمایی را به‌صورت نام‌گذاری‌شده (امضا ← تأییدیه رمزنگاری‌شده ← تغییر هش) مشخص می‌کند.

**رفتار پذیرش:** ایجاد پاد ← شکست در راستی‌آزمایی ← **رد (`Deny`)**. رویدادهای رد شدن را در بخش `policy` از `Evidence Pack` ثبت کنید.

**اتصال `CP 8 ← CP 9`:** اگر امکان اجرای هشی متفاوت از هش تأییدشده هنگام انتشار وجود داشته باشد، بررسی امضا به‌تنهایی کافی نیست. `Evidence Pack` (یا تأییدیه رمزنگاری‌شده رجیستری) را در اختیار لایه پذیرش/`Conftest` قرار دهید تا مطمئن شوید `modelArtifact.sha256Digest` دقیقاً برابر با `lifecycleControlGates.cp8_releaseDecisionGate.boundToCp9Digest` است — [اتصال فصل ۶](06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou) و [`policies/cp8_cp9_admission`](../policies/fa/cp8_cp9_admission.md) را ببینید.

**ذخیره‌سازی `KV` و مدل:** `KV` هر تیم/سازمان (`Tenant`) را کاملاً جدا نگه دارید ([فصل ۷](07-llm-rag-security.md#امنیت-kv-cache))؛ بدون ثبت پذیرش ریسک، اجازه ندهید `KV` بین مدل‌های مختلف روی نودهای مشترک `GPU` بازاستفاده شود. برای حفاظت بیشتر از وزن‌های مدل روی دیسک، در کنار امضای رجیستری، الگوهای ماشین مجازی محرمانه (`CVM`) یا والیوم‌های رمزنگاری‌شده را هم بسنجید — البته همچنان `Seccomp`/`AppArmor` را اعمال کنید و آسیب‌پذیری‌های ارتقای سطح دسترسی محلی (`LPE`) روی نود را که می‌توانند به فرار از کانتینر به میزبان `GPU` ختم شوند، به‌سرعت پچ کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Kyverno verifyImages (Sigstore/Cosign)](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/sigstore/)
- [Kyverno ImageValidatingPolicy](https://kyverno.io/docs/policy-types/image-validating-policy/)
- رویه زنجیره تأمین OpenSSF SLSA / Sigstore

**راهنمای پیاده‌سازی (همین راهنما)**
- [منشأ و امضاسازی](05-model-artifact-supply-chain.md#منشأ-و-امضا) (فصل ۵)
- [نقطه کنترل چرخه عمر ۹](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)
- [`policies/`](../policies/fa/README.md)

## Docker Model Runner در برابر سرویس‌دهی خوشه‌ای

**Docker Model Runner (DMR)** ابزاری برای توسعه‌دهندگان و محیط `CI` است تا مدل‌های بسته‌بندی‌شده با `OCI` را روی سیستم شخصی یا Compose اجرا کنند و API سازگار با OpenAI در اختیار داشته باشند ([مستندات](https://docs.docker.com/ai/model-runner/)). حتی ممکن است روی سرورهای پشتیبانی‌شده NVIDIA از **vLLM به‌عنوان موتور** استفاده کند. اما این موضوع به‌هیچ‌وجه `DMR` را به جایگزینی برای معماری کلاستری این فصل تبدیل **نمی‌کند**:

| دغدغه | `DMR` / لپ‌تاپ-CI | این فصل (K8s) |
|---|---|---|
| احراز هویت روی API استنتاج | معمولاً به‌طور پیش‌فرض وجود ندارد | کلیدهای API، دروازه و `mTLS` به‌صورت ذاتی (`By Design`) |
| پذیرش / قفل کردن هش (`Hash/Digest`) | دستی یا از طریق سیاست `CI` | `Kyverno/OPA` + `CP 9` |
| `KV` چندسازمانی / `NetworkPolicy` | خارج از دامنه | الزامی برای سطوح مشترک `GPU` |
| مسیر ارتقا | بسته‌بندی در رجیستری سازمانی، سپس ورود به کنترل‌های K8s | راستی‌آزمایی هنگام پذیرش؛ رد پیش‌فرض در خطا (`Fail-closed`) |

از `DMR` در سناریوهای [پیوست E.1.7](17-appendix-e-implementation-reference.md#e17-استنتاج-محلی-توسعهدهنده-docker-model-runner) استفاده کنید؛ برای محیط عملیاتی، همان کنترل‌های زیر را پیاده کنید (و برای نحوه بسته‌بندی، [بخش آرتیفکت‌های OCI فصل ۵](05-model-artifact-supply-chain.md#مدلها-به-عنوان-آرتیفکتهای-oci-لایه-توزیع) را ببینید).

## vLLM روی Kubernetes — الگوی استقرار امن

پروژه [vLLM production-stack](https://github.com/vllm-project/production-stack) نحوه استقرار با `Helm` و محافظت با کلید API را مستند کرده است:

| کنترل | پیاده‌سازی |
|---|---|
| احراز هویت API | مقدار `vllmApiKey` در Helm values ← متغیر محیطی `VLLM_API_KEY`؛ روتر توکن‌های Bearer را بررسی می‌کند |
| کلیدهای چندسازمانی (`Multi-tenant`) | vLLM از فهرست کلیدهای جداشده با کاما به‌صورت بومی پشتیبانی می‌کند؛ روتر `production-stack` فهرست مجاز را اعمال می‌کند ([PR #937](https://github.com/vllm-project/production-stack/pull/937)) |
| دسترسی به مدل‌های HF | دریافت `HF_TOKEN` از `Kubernetes Secret`، نه ذخیره به‌صورت متن ساده در Git |
| بررسی سلامت (`Health Check`) | اندپوینت `/health` برای `Liveness` و `Readiness` |

آموزش مرجع: `production-stack/tutorials/11-secure-vllm-serve.md`

```yaml
# Minimal pattern (adapt from production-stack values-11-secure-vllm.yaml)
servingEngineSpec:
  vllmApiKey:
    secretName: inference-api-key
    secretKey: VLLM_API_KEY
  modelSpec:
    - name: llama3
      repository: vllm/vllm-openai
      tag: latest   # Prefer digest pin in production: image@sha256:...
      modelURL: meta-llama/Llama-3.1-8B-Instruct
      requestGPU: 1
```

**چک‌لیست MLSecOps برای vLLM (اعمال‌شده در سیاست نمونه [`policies/k8s/inference_workload.rego`](../policies/fa/k8s-README.md)):**

- [ ] پیش از استقرار، هش ایمیج را قفل کرده (`@sha256:...`) و امضای آن را با `cosign` تأیید کنید؛ پرچم `--trust-remote-code` و مسیرهای ریشه یا سیستمی `--allowed-local-media-path` را ممنوع کنید.
- [ ] تنظیم مقدار غیرخالی `VLLM_API_KEY` برای هر تیم/سازمان یا محیط (از طریق `secretKeyRef`؛ هرگز به‌صورت متن ساده در `env` یا آرگومان‌های خط فرمان).
- [ ] هیچ `hostPort`، `hostNetwork`/`hostPID`/`hostIPC`/`hostPath` یا سرویس مستقیم `LoadBalancer`/`NodePort`/`externalIPs` بدون دروازه/WAF وجود نداشته باشد.
- [ ] اعمال `Restricted PSS` روی کانتینرها و `initContainers`: تنظیم `runAsNonRoot: true`، `runAsUser != 0`، `seccompProfile: RuntimeDefault`/`Localhost`، `procMount != Unmasked`، `capabilities.drop: ["ALL"]`، `readOnlyRootFilesystem: true`، `resources.limits.memory` و `automountServiceAccountToken: false`.
- [ ] پاک‌سازی حافظه `GPU` برای آسیب‌پذیری‌های هم‌رده در نظر گرفته شده است (به‌عنوان نمونه، `LeftoverLocals` در فصل ۱۳).
- [ ] `NetworkPolicy` دسترسی به پورت `8000` روتر و موتور را فقط به سرویس‌های مجاز محدود می‌کند.

**مرجع بالادستی:** [vLLM production-stack — آموزش سرو امن vLLM](https://github.com/vllm-project/production-stack/blob/main/tutorials/11-secure-vllm-serve.md) و مقادیر Helm آن — این پیکربندی را با کلاستر خودتان تطبیق دهید و تست کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [vLLM production-stack](https://github.com/vllm-project/production-stack)
- [PR #937 - کلیدهای API چندسازمانی](https://github.com/vllm-project/production-stack/pull/937)

**راهنمای پیاده‌سازی (همین راهنما)**
- [مطالعه موردی LeftoverLocals](13-case-studies.md#آسیبپذیری-leftoverlocals-cve-2023-4969-رخداد-مستندشده) (فصل ۱۳)
- [جداسازی GPU](#جداسازی-gpu-و-استنتاج-اشتراکی) (همین فصل)

**نکات عملیاتی و دامنه**
- *قطعه Helm صرفاً نمونه است — هش ایمیج را قفل کنید و پیش از ارتقا در محیط غیراصلی آزمایش کنید*

## KServe و سرویس‌دهی عمومی مدل

[KServe](https://github.com/kserve/kserve) یکی از لایه‌های رایج سرویس‌دهی مدل روی Kubernetes است. کنترل‌های `MLSecOps` مستقل از فریم‌ورک باید روی آن پیاده شوند:

| کنترل | کاربرد در KServe / سرویس‌دهی عمومی |
|---|---|
| احراز هویت و مجوزدهی (`AuthN/Z`) | مجوزدهی Istio/Knative، پراکسی OAuth2 یا دروازه هوش مصنوعی بیرونی |
| ذخیره‌سازی مدل | فایل‌های مدل بسته‌بندی‌شده با `OCI` امضاشده یا اسنپ‌شات‌های `PVC` امضاشده؛ راستی‌آزمایی پیش از انتشار `Predictor` |
| مقیاس‌دهی خودکار | `HPA` روی سرویس‌ها/بارهای کاری `GPU` — پایش برای جلوگیری از **ربایش توان پردازشی (`Compute Hijacking`)** (فصل ۳ و ۱۰) |
| انتشار تدریجی / سایه (`Canary / Shadow`) | تقسیم تدریجی ترافیک (`Canary`) در KServe — هماهنگ با کنترل‌های آموزش مستمر (`CT`) فصل ۶ |

هیچ‌وقت `InferenceService` را بدون گاردریل‌های دروازه، مستقیم روی اینترنت باز نگذارید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- مستندات پروژه [KServe](https://github.com/kserve/kserve)

**راهنمای پیاده‌سازی (همین راهنما)**
- [روش‌های استقرار امن برای مدل‌های بازآموزی‌شده](06-pipeline.md#روشهای-استقرار-امن-برای-مدلهای-بازآموزیشده) (فصل ۶)
- [ربایش توان پردازشی هوش مصنوعی](03-threat-landscape.md#ربایش-توان-محاسباتی-هوش-مصنوعی-اثباتشده-الگوهای-فعال) (فصل ۳)

## جداسازی GPU و استنتاج اشتراکی

رخدادهای واقعی مرتبط با `GPU` (مثل آسیب‌پذیری `LeftoverLocals` / `CVE-2023-4969` و ماینینگ رمزارز روی کلاسترهای آلوده Ray/vLLM) نشان می‌دهند که **برش زمانی نرم‌افزاری (`Software Time-slicing`) به‌تنهایی برای محیط‌های حساس چندسازمانی کافی نیست**.

| ریسک | کنترل |
|---|---|
| نشت حافظه `GPU` بین پردازش‌ها | به‌روزرسانی درایور، پاک‌سازی حافظه و ایزوله‌سازی پردازش (فصل ۱۳) |
| نشت `KV Cache` بین تیم‌ها/سازمان‌ها | تفکیک کش به‌ازای هر تیم/سازمان (`Tenant`)؛ پاک‌سازی نشست؛ پرهیز از کلید کش مشترک و پایدار (`Sticky`)؛ ببینید [امنیت KV Cache فصل ۷](07-llm-rag-security.md#امنیت-kv-cache) (بازسازی در برابر کانال جانبی پیشوند؛ ماندگاری `CAG`) |
| کانال‌های جانبی روی `GPU` مشترک | `NVIDIA MIG` یا اختصاص `GPU` مجزا به هر سطح حساس |
| سرویس‌ها/بارهای کاری غیرمجاز روی `GPU` | `Node Taints` با `nvidia.com/gpu`، تعیین سهمیه (`Quota`)، و قواعد `Falco` برای پردازش‌های غیرمنتظره `GPU` |
| ماینینگ رمزارز (`Cryptomining`) | پایش زمان اجرا و تشخیص ناهنجاری مصرف `GPU` نسبت به الگوی عادی استنتاج |

پایش امنیتی استنتاج نباید فقط معیارهای کیفیت مدل را بررسی کند؛ باید **سیگنال‌های رفتاری سرویس‌دهی** (مثل خط مبنای هندلرها و ناهنجاری مصرف شتاب‌دهنده) را هم زیر نظر بگیرد ([تحلیل مشاهده‌پذیری استنتاج ARMO](https://www.armosec.io/blog/observability-for-ai-inference-servers/)).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969) (LeftoverLocals)؛ مستندات `NVIDIA MIG` (سازنده)

**راهنمای پیاده‌سازی (همین راهنما)**
- [فصل ۷ — امنیت KV Cache](07-llm-rag-security.md#امنیت-kv-cache)
- [مطالعه موردی LeftoverLocals](13-case-studies.md#آسیبپذیری-leftoverlocals-cve-2023-4969-رخداد-مستندشده) (فصل ۱۳)
- [معیارهای امنیتی](10-monitoring-soc-ir.md#معیارهای-امنیتی) (فصل ۱۰)

## امنیت زمان اجرا در خوشه

| ابزار | نقش در MLSecOps |
|---|---|
| **Falco** | تشخیص باز شدن شل (`Shell`) در پادهای استنتاج، اتصال‌های خروجی مشکوک و ماینرهای رمزارز |
| **Tetragon/eBPF** | مشاهده‌پذیری دقیق در سطح پردازش و شبکه |
| **KubeArmor** | اعمال سیاست و ممیزی برای مقاوم‌سازی پادهای ML |
| **Cilium Hubble** | نمایش جریان‌های شبکه برای دیباگ `NetworkPolicy` و شکار تهدید (`Threat Hunting`) |

هشدارهای زمان اجرا را در پلی‌بوک‌های عملیاتی `SOC` به تکنیک‌های `MITRE ATLAS` نگاشت کنید (فصل ۱۰).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- `MITRE ATLAS`: تکنیک‌های زمان اجرا و زیرساخت (نگاشت در پلی‌بوک‌های عملیاتی `SOC`)؛ Falco، Tetragon/eBPF، KubeArmor، Cilium Hubble - مستندات پروژه‌های بالادستی

**راهنمای پیاده‌سازی (همین راهنما)**
- [مهندسی کشف (Detection Engineering)](10-monitoring-soc-ir.md#مهندسی-کشف-detection-engineering) (فصل ۱۰)
- [تحلیل تهدید با MITRE ATLAS](10-monitoring-soc-ir.md#تحلیل-تهدید-با-mitre-atlas) (فصل ۱۰)

## کنترل ترافیک خروجی (Egress) برای بارهای کاری عاملی

وقتی ایجنت‌ها (`Agents`) **داخل** کلاستر اجرا می‌شوند و به‌صورت پویا ترافیک خروجی می‌سازند، این چهار گام را اجرا کنید:

1. یک **دروازه خروجی (`Egress Gateway`)** (مثل Envoy یا Squid) با فهرست مجاز دامنه و لاگ‌گیری کامل مستقر کنید.
2. دسترسی مستقیم پادهای ایجنت به اینترنت را به‌طور کامل ببندید.
3. پیش از اضافه کردن هر مقصد خروجی جدید، تأیید انسانی (`Intent Gate` — کنترل مجوز پیش از اجرای ابزار، فصل ۸) را اجباری کنید.
4. لاگ‌های خروجی را در `SIEM` با تله‌متری پرامپت و فراخوانی ابزارها همبسته‌سازی کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Application Security Standards - پلی‌بوک ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**راهنمای پیاده‌سازی (همین راهنما)**
- [`Intent Gate`](08-agentic-ai-security.md#دروازه-قصد-intent-gate) (فصل ۸)
- [داده‌های مورد نیاز برای تله‌متری](10-monitoring-soc-ir.md#دادههای-مورد-نیاز-برای-تلهمتری) (فصل ۱۰)

## سرورهای MCP روی Kubernetes

وقتی سرورهای ابزار `MCP` به‌شکل سایدکار یا `Deployment` جداگانه داخل کلاستر اجرا می‌شوند، علاوه بر کنترل‌های ایزوله‌سازی استنتاج، کنترل‌های اختصاصی `MCP` از [فصل ۷](07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) را هم روی آن‌ها پیاده کنید:

| ریسک | کنترل |
|---|---|
| سرور `MCP` با `ClusterRole` | فضای نام اختصاصی؛ بدون `cluster-admin`؛ `RBAC` محدود به دقیقاً همان API مورد نیاز |
| ایمیج `MCP` امضانشده | راستی‌آزمایی `cosign` با Kyverno (مثل سرویس استنتاج) |
| تغییر مخفیانه ابزار بعد از نصب (`Rug Pull`) در زمان اجرا | دروازه سایدکار `MCP` با قفل کردن هش `tools/list` و ثبت هر تغییر اسکیما در `SIEM` |
| سایدکار `MCP` غیرمجاز (`Shadow`) | رد پذیرش کانتینرهای `MCP` با نام‌های ثبت‌نشده از طریق فهرست مجاز در Kyverno |
| ترافیک خروجی از پاد (Pod) `MCP` | سیاست شبکه `Default-deny` و عبور تمام درخواست‌های HTTP ابزار از `Egress Gateway` |

همراه با بررسی مانیفست‌های کلاستر، سورس‌کد سرور `MCP` را هم بررسی کنید (مثلاً با `mcps-audit`، فصل ۱۲).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- فهرست `OWASP MCP Top 10`: `MCP03`، `MCP09`

**راهنمای پیاده‌سازی (همین راهنما)**
- [امنیت پروتکل زمینه مدل (MCP)](07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) (فصل ۷)
- [پیوست: مرجع آگاهی‌بخش دستورات ابزار](12-threat-control-tools-map.md#پیوست-مرجع-اطلاعرسان-دستورات-ابزارها) (فصل ۱۲)

## نگاشت به نقاط کنترل چرخه عمر

| نقطه کنترل چرخه عمر | کنترل Kubernetes |
|---|---|
| ۳ — بررسی امنیت و کیفیت | اسکن `IaC` روی مانیفست‌های کلاستر و اسکن ایمیج‌های استنتاج |
| ۸ — تصمیم‌گیری انتشار | بررسی سیاست: مستند کردن وضعیت `NetworkPolicy`، `Kyverno` و `PSA` |
| ۹ — یکپارچگی و منشأ | امضای `Cosign` برای ایمیج/آرتیفکت مدل و راستی‌آزمایی با `Kyverno` هنگام پذیرش |
| ۱۰ — ذخیره‌سازی و پایش | استقرار ایمیج با هش قفل‌شده و ارسال تله‌متری زمان اجرا و `GPU` به `SOC` |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر `OpenSSF MLSecOps` (2025): هم‌ترازی چرخه عمر استقرار/پایش

**راهنمای پیاده‌سازی (همین راهنما)**
- [نقاط کنترل چرخه عمر](06-pipeline.md#نقاط-کنترلی-چرخه-حیات) (فصل ۶)
- [Evidence Pack چیست؟](11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) (فصل ۱۱)

## نمایه ابزارها و مراجع

| منبع | نشانی اینترنتی (URL) |
|---|---|
| vLLM production-stack | https://github.com/vllm-project/production-stack |
| KServe | https://github.com/kserve/kserve |
| راستی‌آزمایی ایمیج Kyverno | https://kyverno.io/docs/policy-types/image-validating-policy/ |
| awesome-MLSecOps (نمایه جامعه) | https://github.com/RiccardoBiosas/awesome-MLSecOps |
| وایت‌پیپر OpenSSF Secure MLOps | https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf |
| کنسول KubeStellar (داشبورد چندخوشه‌ای MLSecOps) | https://github.com/kubestellar/console |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- نشانی‌های بالادستی در جدول (vLLM، KServe، Kyverno و وایت‌پیپر OpenSSF)

**راهنمای پیاده‌سازی (همین راهنما)**
- [نقشه بازار ابزارهای تجاری](12-threat-control-tools-map.md#نقشه-بازار-ابزارهای-تجاری) (فصل ۱۲) برای آشنایی جامع‌تر با ابزارها

**نکات عملیاتی و دامنه**
- *این فهرست فقط جنبه اطلاع‌رسانی دارد و به‌معنای تأیید ابزارها نیست؛ تناسب هر گزینه را با مدل تهدید خودتان بسنجید*

## چک‌لیست حداقل خط مبنا (محیط عملیاتی سطح ۲)

- [ ] فضای نام‌های اختصاصی با `PSA` سطح `restricted` (`runAsNonRoot`، `seccompProfile`، `readOnlyRootFilesystem`، بدون `host*`/`hostPort`/`procMount: Unmasked`) — قابل بررسی با [`policies/k8s/`](../policies/fa/k8s-README.md)
- [ ] `NetworkPolicy` با رد پیش‌فرض و عبور ترافیک ورودی فقط از دروازه (بدون `LoadBalancer`/`NodePort`/`externalIPs` خام)
- [ ] مسدودسازی ایمیج‌های امضانشده یا بدون هش قفل‌شده (`@sha256:`) و پرچم `--trust-remote-code` در فضای نام‌های عملیاتی توسط `Kyverno` یا `OPA`
- [ ] پادهای استنتاج: کاربر غیرریشه، حذف همه قابلیت‌ها (`ALL`)، مقدار `automountServiceAccountToken: false`، محدودیت صریح `resources.limits.memory` و دریافت کلیدها و رمزهای حساس (`Secrets`) از طریق External Secrets یا `secretKeyRef`
- [ ] محافظت از `vLLM`/`KServe` با `VLLM_API_KEY` غیرخالی یا `OAuth` روی دروازه
- [ ] مستندسازی راهبرد جداسازی `GPU` (`MIG` یا نودهای اختصاصی برای تیم‌ها/سازمان‌های حساس)
- [ ] فعال بودن قواعد زمان اجرا برای کشف سوءاستفاده از `GPU` و ماینینگ رمزارز
- [ ] استقرار فقط برای ایمیج‌های امضاشده با هش قفل‌شده که به `Evidence Pack` متصل هستند

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد Kubernetes؛ راستی‌آزمایی `cosign` با `Kyverno`

**راهنمای پیاده‌سازی (همین راهنما)**
- [سطح ۲: عملیاتی](14-maturity-roadmap.md#سطح-۲-عملیاتی) (فصل ۱۴)
- موارد [چک‌لیست حداقل استاندارد](#چکلیست-حداقل-خط-مبنا-محیط-عملیاتی-سطح-۲) در بالا

## اصل عملی

Kubernetes امنیت **محل** اجرای مدل را تأمین می‌کند؛ اما `MLSecOps` مشخص می‌کند **چه چیزی** در حال اجرا است و اصلاً **اجازه ارتقا** دارد یا نه. سخت‌سازی کلاستر بدون کنترل‌های یکپارچگی چرخه عمر و تصمیم انتشار ناقص است — درست مثل وقتی که یک مدل امضاشده را داخل یک فضای نام کاملاً باز رها کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- وایت‌پیپر `OpenSSF MLSecOps` (2025): یکپارچگی زیرساخت + چرخه عمر

**راهنمای پیاده‌سازی (همین راهنما)**
- [مدل تصمیم‌گیری انتشار](06-pipeline.md#مدل-تصمیمگیری-انتشار) (فصل ۶)
- [معماری مرجع](#معماری-مرجع) (همین فصل)

## خلاصه عملی

1. سرویس استنتاج را در فضای نام اختصاصی با `RBAC` کمترین دسترسی ایزوله کنید.
2. ترافیک شبکه را به‌صورت پیش‌فرض ببندید و استنتاج را فقط از طریق `AI Gateway` در دسترس بگذارید.
3. در فضای نام‌های عملیاتی، راستی‌آزمایی `cosign` را در مرحله پذیرش اجباری کنید.
4. برای `vLLM`، کلیدهای API و `Secrets` را طبق الگوی `production-stack` مدیریت کنید — هیچ‌وقت کلیدها را در Git کامیت نکنید.
5. حافظه `GPU` و استنتاج اشتراکی را یک تهدید جدی و درجه‌یک ببینید (`LeftoverLocals` و `KV Cache`).
6. کنترل‌های کلاستر را برای هر آرتیفکت مدل و ایمیج ارتقایافته به رکورد `Evidence Pack` متصل کنید.

### مراجع / نگاشت منابع

**راهنمای پیاده‌سازی (همین راهنما)**
- [کارت معماری LLM با میزبانی داخلی E.1.3](17-appendix-e-implementation-reference.md#e13-llm-خودمیزبان-vllmkserve-روی-kubernetes) (فصل ۱۷)؛ بخش‌های بالا در همین فصل
- [پیوست E.7.3 — مثال عملی گام‌به‌گام پلتفرم مدل با میزبانی داخلی](17-appendix-e-implementation-reference.md#e73-مثال-c-پلتفرم-مدل-خودمیزبان-vllmkserve-روی-kubernetes) (پذیرش + سرویس‌دهی + جداسازی KV/GPU)
