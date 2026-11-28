# فصل ۱۶: مرجع استقرار Kubernetes

## هدف

این فصل **الگوهای مرجع عملیاتی** را برای استقرار و مقاوم‌سازی استنتاج یادگیری ماشین و مدل‌های زبانی بزرگ (`ML/LLM`) در Kubernetes ارائه می‌دهد. این فصل کنترل‌های چندمستأجری (multi-tenant) در [فصل ۷](07-llm-rag-security.md) و نقاط تصمیم‌گیری چرخه عمر در [فصل ۶](06-pipeline.md) را با کنترل‌های ملموس در سطح خوشه (cluster) تکمیل می‌کند.

> **دامنه:** استنتاج سازمانی بومی ابر (vLLM، KServe، Triton، Ray Serve، دروازه‌های سفارشی). الگوهای Edge/IoT و پردازنده گرافیکی محرمانه (`TEE`) خارج از دامنه این فصل باقی می‌مانند — به مستندات فروشنده و چارچوب‌های تخصصی مراجعه کنید.

> **بدون مانیفست خوشه همراه:** الگوهای استقرار Kubernetes زیر راهنمای معماری هستند (بدون YAML خوشه یا نمودار Helm همراه). زیرساخت به‌عنوان کد (`IaC`) را در محیط خود با استفاده از مراجع بالادستیِ نگه‌داری‌شده (vLLM production-stack، نمونه‌های سیاست Kyverno، مستندات KServe) پیاده‌سازی و **آزمون** کنید. طرح‌واره‌های JSON خوانش‌پذیر ماشینِ `Evidence Pack` همراه در [`schemas/`](../schemas/fa/README.md) و نمونه‌های اجرایی پذیرش (admission) مبتنی بر `OPA/Conftest` در [`policies/`](../policies/fa/README.md) (از جمله مقاوم‌سازی بار کاری Kubernetes در [`policies/k8s/`](../policies/fa/k8s-README.md)) قرار دارند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد Kubernetes (`Pod Security Standards`)؛ راهنمای `CNCF security TAG`
- فهرست `OWASP LLM Top 10`: محورهای استقرار و زنجیره تأمین (`LLM03`، `LLM05`)

**راهنمای پیاده‌سازی (همین راهنما)**
- [استقرار بومی ابر و چندمستأجری](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)
- [مدل تصمیم‌گیری انتشار](06-pipeline.md#مدل-تصمیمگیری-انتشار) (فصل ۶)

**نکات عملیاتی و دامنه**
- *چیدمان فضای نام (namespace) و نام‌های سیاست Kyverno الگوهای نمایشی هستند - آن‌ها را با خط مبنای خوشه خود راستی‌آزمایی کنید*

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

*شکل - معماری مرجع لایه‌بندی‌شده برای استنتاج ML/LLM در Kubernetes، با نگاشت لایه‌های لبه (edge)، فضای نام، پذیرش (admission)، شبکه، بار کاری، زمان اجرا و زنجیره تأمین به اهداف امنیتی و کنترل‌های آن‌ها.*

| لایه | هدف امنیتی | نمونه کنترل |
|---|---|---|
| لبه (Edge) | احراز هویت (`AuthN`)، محدودسازی نرخ (rate limit)، سیاست پرامپت | دروازه هوش مصنوعی (AI Gateway) (فصل ۷) |
| فضای نام (Namespace) | جداسازی شعاع انفجار (blast-radius) | تفکیک `ai-inference`، `ai-gateway`، `ai-training` |
| پذیرش (Admission) | مسدودسازی ایمیج امضانشده | Kyverno `verifyImages` / `ImageValidatingPolicy` |
| شبکه | کاهش حرکت جانبی (lateral movement) | رد پیش‌فرض (Default-deny) + فهرست مجاز صریح خروجی (egress allowlist) |
| بار کاری (Workload) | کمترین دسترسی (Least privilege) | حالت `Restricted` در `PSA`، کاربر غیرریشه (non-root)، حذف قابلیت‌ها (`dropped caps`)، استخرهای گره GPU |
| زمان اجرا (Runtime) | کشف حمله | قواعد Falco/Tetragon برای سوءاستفاده از GPU و استخراج رمزارز (cryptomining) |
| زنجیره تأمین | یکپارچگی مدل | راستی‌آزمایی `Cosign` هنگام استقرار + ایمیج‌های پین‌شده با دایجست |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد Kubernetes (`Pod Security Standards`)؛ `CNCF security TAG` - مدل دفاع لایه‌بندی‌شده

**راهنمای پیاده‌سازی (همین راهنما)**
- [هدف](#هدف) (همین فصل)
- [استقرار بومی ابر و چندمستأجری](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)

## پیش‌نیازها

| نیازمندی | نکات |
|---|---|
| Kubernetes نسخه `1.25+` | پشتیبانی از `NetworkPolicy` الزامی است |
| `CNI` دارای اعمال سیاست | Calico، Cilium یا معادل آن |
| موتور سیاست‌گذاری | Kyverno یا OPA Gatekeeper |
| ایمیج‌های امضاشده | کلیدهای `Cosign`/`Sigstore` پیکربندی‌شده در خوشه |
| اپراتور GPU (در صورت کاربرد) | NVIDIA GPU Operator یا گره‌های GPU مدیریت‌شده ابری |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/) (خط مبنای نسخه `1.25+`)

**راهنمای پیاده‌سازی (همین راهنما)**
- [معماری مرجع](#معماری-مرجع) (همین فصل)

**نکات عملیاتی و دامنه**
- *نیازمندی‌های نسخه و CNI حداقل معیارها هستند - آن‌ها را با استاندارد خوشه تیم پلتفرم خود راستی‌آزمایی کنید*

## جداسازی فضای نام و RBAC

با **آموزش (training)**، **استنتاج (inference)**، **دروازه (gateway)** و **مشاهده‌پذیری (observability)** به‌عنوان حوزه‌های اعتماد مجزا رفتار کنید. فضاهای نام استنتاج در محیط عملیاتی باید:

- از سطح `restricted` در `Pod Security Admission` (یا معادل سازمانی آن) استفاده کنند.
- بارهای کاری را تحت `ServiceAccount`های اختصاصی و **بدون** هیچ اتصال `cluster-admin` اجرا کنند.
- `automountServiceAccountToken` را مسدود کنند، مگر آنکه یک سایدکار واقعاً به دسترسی API نیاز داشته باشد.
- فضاهای نام **آزمایشی (staging)** و **عملیاتی (production)** را با مسیرهای رجیستری و کلیدهای امضای متفاوت از هم جدا کنند.

**مراجع بالادستی:** [استانداردهای امنیت پاد Kubernetes](https://kubernetes.io/docs/concepts/security/pod-security-standards/)، [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).

| ضدالگو (Anti-pattern) | جایگزین صحیح |
|---|---|
| فضای نام `default` واحد برای بارهای کاری ML | فضاهای نام اختصاصی به ازای هر مرحله چرخه عمر |
| حساب `SA` استنتاج با دسترسی نوشتن روی Secretها | حساب `SA` فقط-خواندنی؛ مدیریت Secretها از طریق External Secrets Operator |
| دسترسی مشترک `cluster-admin` برای دانشمندان داده | `RBAC` محدود به فضای نام + ممیزی دسترسی اضطراری (break-glass) |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [استانداردهای امنیت پاد Kubernetes](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)

**راهنمای پیاده‌سازی (همین راهنما)**
- [استقرار بومی ابر و چندمستأجری](07-llm-rag-security.md#استقرار-بومی-ابر-و-چندمستاجری) (فصل ۷)

## سیاست شبکه — رد پیش‌فرض (default deny)

پادهای استنتاج هوش مصنوعی نباید دسترسی خروجی (egress) نامحدود داشته باشند. به‌ویژه بارهای کاری عاملی (agentic) ممکن است در زمان اجرا APIهای بیرونی پیش‌بینی‌ناپذیری را فراخوانی کنند؛ **دیدپذیری + فهرست مجاز** بهتر از وانمود کردن به اینکه می‌توانید هر مقصد را در زمان استقرار پیش‌بینی کنید است ([دفترچه عملیات استانداردهای امنیت کاربرد درباره ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)).

الگوی پیشنهادی:

1. اعمال **رد پیش‌فرض (Default-deny)** برای تمام ترافیک ورودی (ingress) و خروجی (egress) در فضای نام استنتاج.
2. اجازه دادن به ترافیک ورودی **فقط** از برچسب (label) فضای نام یا پادِ دروازه هوش مصنوعی (AI gateway).
3. اجازه دادن صریح به ترافیک خروجی فقط به مقصد: `DNS`، پایگاه داده برداری داخلی (internal vector DB)، جمع‌آورنده مشاهده‌پذیری و APIهای بیرونی تاییدشده (در صورت امکان از طریق دروازه خروجی / egress gateway).
4. ثبت رخداد درخواست‌های خروجی در دروازه یا پروکسی خروجی برای همبستگی در `SOC` (فصل ۱۰).

**مراجع بالادستی:** [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)، [راهنمای سیاست شبکه Cilium](https://docs.cilium.io/en/stable/security/policy/).

برای استقرارهای مبتنی بر مش سرویس (service mesh)، سیاست `NetworkPolicy` را با **سیاست‌های مجوزدهی Istio/Linkerd** (`mTLS` + قواعد لایه `L7`) مطابق توضیحات جدول چندمستأجری فصل ۷ تکمیل کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [راهنمای سیاست شبکه Cilium](https://docs.cilium.io/en/stable/security/policy/)
- [Application Security Standards - دفترچه عملیات ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**راهنمای پیاده‌سازی (همین راهنما)**
- [مقاوم‌سازی پیشرفته چندمستأجری](07-llm-rag-security.md#سختسازی-پیشرفته-چندمستاجری) (فصل ۷)
- [یکپارچه‌سازی با SOC](10-monitoring-soc-ir.md#یکپارچهسازی-با-soc) (فصل ۱۰)

## کنترل پذیرش — راستی‌آزمایی ایمیج‌های امضاشده

ایمیج‌های کانتینر یا مدل امضانشده یا دستکاری‌شده نباید در فضاهای نام استنتاج عملیاتی زمان‌بندی (schedule) شوند. این کنترل را با **نقطه کنترل ۹ (یکپارچگی و منشأ / Integrity and Provenance)** و سیاست ارتقای رجیستری (فصل ۵) هم‌راستا کنید.

ابزار Kyverno می‌تواند امضاهای `cosign` را هنگام پذیرش اعمال کند. رویه‌های زنجیره تأمین `OWASP`/`OpenSSF` به موارد زیر نگاشت می‌شوند:

- **راستی‌آزمایی امضا** — ایمیج امضاشده با کلید سازمانی یا `GitHub OIDC` بدون کلید (keyless)
- **تصدیق‌نامه‌های اختیاری (Optional attestations)** — منشأ `SLSA`، `SBOM` (فرمت `CycloneDX`)، نوع سفارشی منشأ مدل (model-provenance)

**مراجع بالادستی:** [Kyverno verifyImages (Sigstore/Cosign)](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/sigstore/)، [کتابخانه سیاست Kyverno — verify-image](https://artifacthub.io/packages/kyverno/kyverno-policies/verify-image).

برای Kyverno نسخه `1.18+`، مهاجرت به [`ImageValidatingPolicy`](https://kyverno.io/docs/policy-types/image-validating-policy/) را برای گزارش‌های ممیزی شفاف‌تر و مراحل نام‌گذاری‌شده راستی‌آزمایی (امضا ← تصدیق‌نامه ← تغییر دایجست) مد نظر قرار دهید.

**رفتار پذیرش:** ایجاد پاد ← شکست راستی‌آزمایی ← **رد (`Deny`)**. رویدادهای رد شدن را در بخش `policy` از `Evidence Pack` ثبت کنید.

**اتصال `CP 8 ← CP 9`:** راستی‌آزمایی امضا به‌تنهایی کافی نیست اگر دایجستی متفاوت از دایجست تاییدشده هنگام انتشار همچنان بتواند زمان‌بندی شود. `Evidence Pack` (یا تصدیق‌نامه رجیستری) را به پذیرش/`Conftest` بدهید تا `modelArtifact.sha256Digest` برابر با `lifecycleControlGates.cp8_releaseDecisionGate.boundToCp9Digest` باشد — [اتصال فصل ۶](06-pipeline.md#پیوند-دادن-cp-8-به-cp-9-بستن-شکاف-toctou) و [`policies/cp8_cp9_admission`](../policies/fa/cp8_cp9_admission.md) را ببینید.

**ذخیره‌سازی `KV` و مدل:** `KV` مستأجرها را تفکیک‌شده نگه دارید ([فصل ۷](07-llm-rag-security.md#امنیت-kv-cache))؛ استفاده مجدد از `KV` بین مدل‌ها را روی گره‌های GPU مشترک بدون پذیرش ریسک ثبت‌شده فعال نکنید. برای ذخیره‌سازی وزن‌های مدل با اطمینان بالا روی دیسک، علاوه بر امضای رجیستری، الگوهای ماشین مجازی محرمانه (`CVM`) / حجم‌های رمزنگاری‌شده (ذخیره‌سازهای نوظهور سبک `CVM`) را ارزیابی کنید — همچنان `Seccomp`/`AppArmor` را اعمال کنید و دسته‌های آسیب‌پذیری ارتقای امتیاز محلی گره (`LPE`) را که امکان فرار از کانتینر به میزبان GPU را فراهم می‌کنند اصلاح (patch) نمایید.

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

**Docker Model Runner (DMR)** روشی متمرکز بر توسعه‌دهنده/CI برای دریافت مدل‌های بسته‌بندی‌شده `OCI` و ارائه APIهای سازگار با OpenAI روی ایستگاه کاری یا پشته Compose است ([مستندات](https://docs.docker.com/ai/model-runner/)). این ابزار حتی ممکن است روی میزبان‌های NVIDIA پشتیبانی‌شده از **vLLM به‌عنوان موتور** استفاده کند. این موضوع به‌هیچ‌وجه `DMR` را به جایگزینی برای الگوی خوشه‌ای این فصل تبدیل **نمی‌کند**:

| دغدغه | `DMR` / لپ‌تاپ-CI | این فصل (K8s) |
|---|---|---|
| احراز هویت روی API استنتاج | معمولاً به‌طور پیش‌فرض وجود ندارد | کلیدهای API / دروازه / `mTLS` مطابق طراحی |
| پذیرش / اتصال دایجست | دستی / سیاست CI | Kyverno/OPA + `CP 9` |
| `KV` چندمستأجری / `NetworkPolicy` | خارج از دامنه | الزامی برای سطوح GPU مشترک |
| مسیر ارتقا | بسته‌بندی در رجیستری سازمانی، سپس ورود به کنترل‌های K8s | راستی‌آزمایی هنگام پذیرش؛ شکست بسته (fail closed) |

از `DMR` در مواردی استفاده کنید که [پیوست E.1.7](17-appendix-e-implementation-reference.md#e17-استنتاج-محلی-توسعهدهنده-docker-model-runner) صدق می‌کند؛ استنتاج عملیاتی را بر پایه کنترل‌های زیر نگه دارید (و [مصنوعات OCI فصل ۵](05-model-artifact-supply-chain.md#مدلها-به-عنوان-آرتیفکتهای-oci-لایه-توزیع) را برای بسته‌بندی ببینید).

## vLLM روی Kubernetes — الگوی استقرار امن

پروژه [vLLM production-stack](https://github.com/vllm-project/production-stack) استقرار مبتنی بر Helm را همراه با حفاظت کلید API مستند می‌کند:

| کنترل | پیاده‌سازی |
|---|---|
| احراز هویت API | مقدار `vllmApiKey` در Helm values ← متغیر محیطی `VLLM_API_KEY`؛ مسیریاب توکن‌های Bearer را اعتبارسنجی می‌کند |
| کلیدهای چندمستأجری | فهرست کلیدهای جداشده با کاما به‌صورت بومی توسط vLLM پشتیبانی می‌شود؛ مسیریاب `production-stack` فهرست مجاز را اعمال می‌کند ([PR #937](https://github.com/vllm-project/production-stack/pull/937)) |
| دسترسی به مدل‌های HF | `HF_TOKEN` از `Kubernetes Secret`، نه مقادیر ساده در git |
| بررسی‌های سلامت | نقطه پایانی `/health` برای بررسی زنده بودن (liveness) و آمادگی (readiness) |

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

- [ ] ایمیج پیش از استقرار با دایجست پین شده (`@sha256:...`) و با `cosign` راستی‌آزمایی شده است؛ `--trust-remote-code` و مسیرهای ریشه/سیستمی `--allowed-local-media-path` را غیرمجاز کنید
- [ ] مقدار غیرخالی `VLLM_API_KEY` (از طریق `secretKeyRef`، هرگز به‌صورت متن ساده در env یا لیترال CLI نباشد) به ازای هر مستأجر یا محیط
- [ ] بدون `hostPort`، `hostNetwork`/`hostPID`/`hostIPC`/`hostPath` یا سرویس مستقیم `LoadBalancer`/`NodePort`/`externalIPs` بدون دروازه/WAF
- [ ] اعمال `Restricted PSS` روی کانتینرها و `initContainers`: مقادیر `runAsNonRoot: true`، `runAsUser != 0`، `seccompProfile: RuntimeDefault`/`Localhost`، `procMount != Unmasked`، `capabilities.drop: ["ALL"]`، `readOnlyRootFilesystem: true`، `resources.limits.memory`، `automountServiceAccountToken: false`
- [ ] پاک‌سازی حافظه GPU پس از آسیب‌پذیری‌های هم‌رده CVE مد نظر قرار گرفته است (ببینید: LeftoverLocals، فصل ۱۳)
- [ ] `NetworkPolicy` مسیریاب + موتور محدود می‌کند که چه کسی می‌تواند به پورت `8000` دسترسی داشته باشد

**مرجع بالادستی:** [vLLM production-stack — آموزش سرو امن vLLM](https://github.com/vllm-project/production-stack/blob/main/tutorials/11-secure-vllm-serve.md) و مقادیر Helm در آن آموزش — آن را در خوشه خود تطبیق دهید و آزمون کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [vLLM production-stack](https://github.com/vllm-project/production-stack)
- [PR #937 - کلیدهای API چندمستأجری](https://github.com/vllm-project/production-stack/pull/937)

**راهنمای پیاده‌سازی (همین راهنما)**
- [مطالعه موردی LeftoverLocals](13-case-studies.md#آسیبپذیری-leftoverlocals-cve-2023-4969-رخداد-مستندشده) (فصل ۱۳)
- [جداسازی GPU](#جداسازی-gpu-و-استنتاج-اشتراکی) (همین فصل)

**نکات عملیاتی و دامنه**
- *قطعه کد Helm نمایشی است - دایجست ایمیج را پین کنید و پیش از ارتقا در محیط غیرعملیاتی آزمون نمایید*

## KServe و سرویس‌دهی عمومی مدل

[KServe](https://github.com/kserve/kserve) یک لایه رایج سرویس‌دهی مدل در Kubernetes است. کنترل‌های MLSecOps فارغ از چارچوب اعمال می‌شوند:

| کنترل | کاربرد در KServe / عمومی |
|---|---|
| احراز هویت/مجوزدهی (`AuthN/Z`) | مجوزدهی Istio/Knative، پروکسی OAuth2 یا دروازه هوش مصنوعی بیرونی |
| ذخیره‌سازی مدل | مصنوعات OCI امضاشده یا اسنپ‌شات‌های PVC امضاشده؛ راستی‌آزمایی پیش از انتشار `Predictor` |
| مقیاس‌دهی خودکار | `HPA` روی بارهای کاری GPU — پایش برای **ربایش توان پردازشی (compute hijacking)** (فصل ۳، فصل ۱۰) |
| قناری / سایه (Canary / shadow) | تقسیم ترافیک قناری KServe — هم‌راستاسازی با کنترل‌های چرخه آموزش پیوسته (`CT`) فصل ۶ |

`InferenceService` را بدون نرده‌های حفاظتی دروازه، مستقیماً در معرض اینترنت قرار ندهید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- مستندات پروژه [KServe](https://github.com/kserve/kserve)

**راهنمای پیاده‌سازی (همین راهنما)**
- [روش‌های استقرار امن برای مدل‌های بازآموزی‌شده](06-pipeline.md#روشهای-استقرار-امن-برای-مدلهای-بازآموزیشده) (فصل ۶)
- [ربایش توان پردازشی هوش مصنوعی](03-threat-landscape.md#ربایش-توان-محاسباتی-هوش-مصنوعی-اثباتشده-الگوهای-فعال) (فصل ۳)

## جداسازی GPU و استنتاج اشتراکی

رخدادهای مرتبط با GPU (آسیب‌پذیری LeftoverLocals `CVE-2023-4969`، استخراج رمزارز روی خوشه‌های آسیب‌دیده Ray/vLLM) نشان می‌دهند که **برش زمانی نرم‌افزاری (software time-slicing) به‌تنهایی برای سطوح حساس چندمستأجری کافی نیست**.

| ریسک | کنترل |
|---|---|
| نشت حافظه GPU بین فرایندها | به‌روزرسانی درایور، پاک‌سازی حافظه، جداسازی فرایند (فصل ۱۳) |
| نشت `KV Cache` بین مستأجرها | کش تفکیک‌شده به ازای مستأجر؛ پاک‌سازی نشست؛ عدم استفاده از کلیدهای کش چسبنده مشترک؛ ببینید [امنیت KV Cache فصل ۷](07-llm-rag-security.md#امنیت-kv-cache) (بازسازی در برابر کانال جانبی پیشوند؛ ماندگاری `CAG`) |
| کانال‌های جانبی هم‌مکانی GPU | `NVIDIA MIG` یا GPU اختصاصی به ازای هر سطح مستأجر |
| بارهای کاری غیرمجاز GPU | لکه‌گذاری گره (`Node taints` با `nvidia.com/gpu`)، سهمیه (quota)، قواعد Falco روی فرایندهای غیرمنتظره GPU |
| استخراج رمزارز (Cryptomining) | پایشگر زمان اجرا + کشف ناهنجاری در مصرف GPU نسبت به خط مبنای مورد انتظار استنتاج |

مشاهده‌پذیری امنیتی استنتاج باید **سیگنال‌های رفتار سرویس‌دهی** (خط مبنای هندلرها، ناهنجاری‌های مصرف شتاب‌دهنده) را ثبت کند، نه فقط معیارهای کیفیت مدل را ([تحلیل مشاهده‌پذیری استنتاج ARMO](https://www.armosec.io/blog/observability-for-ai-inference-servers/)).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [CVE-2023-4969](https://nvd.nist.gov/vuln/detail/CVE-2023-4969) (LeftoverLocals)؛ مستندات `NVIDIA MIG` (فروشنده)

**راهنمای پیاده‌سازی (همین راهنما)**
- [فصل ۷ — امنیت KV Cache](07-llm-rag-security.md#امنیت-kv-cache)
- [مطالعه موردی LeftoverLocals](13-case-studies.md#آسیبپذیری-leftoverlocals-cve-2023-4969-رخداد-مستندشده) (فصل ۱۳)
- [معیارهای امنیتی](10-monitoring-soc-ir.md#معیارهای-امنیتی) (فصل ۱۰)

## امنیت زمان اجرا در خوشه

| ابزار | نقش در MLSecOps |
|---|---|
| **Falco** | کشف باز شدن shell در پادهای استنتاج، اتصالات خروجی غیرمنتظره، ماینرهای رمزارز |
| **Tetragon/eBPF** | مشاهده‌پذیری دقیق در سطح فرایند و شبکه |
| **KubeArmor** | اعمال + ممیزی برای مقاوم‌سازی پادهای ML |
| **Cilium Hubble** | دیدپذیری جریان شبکه برای اشکال‌زدایی `NetworkPolicy` و شکار تهدید |

هشدارهای زمان اجرا را در کتابچه‌های عملیات `SOC` به تکنیک‌های `MITRE ATLAS` نگاشت کنید (فصل ۱۰).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- `MITRE ATLAS`: تکنیک‌های زمان اجرا و زیرساخت (نگاشت در کتابچه‌های عملیات SOC)؛ Falco، Tetragon/eBPF، KubeArmor، Cilium Hubble - مستندات پروژه‌های بالادستی

**راهنمای پیاده‌سازی (همین راهنما)**
- [مهندسی کشف (Detection Engineering)](10-monitoring-soc-ir.md#مهندسی-کشف-detection-engineering) (فصل ۱۰)
- [تحلیل تهدید با MITRE ATLAS](10-monitoring-soc-ir.md#تحلیل-تهدید-با-mitre-atlas) (فصل ۱۰)

## کنترل ترافیک خروجی (Egress) برای بارهای کاری عاملی

هنگامی که عامل‌ها (agents) **درون** خوشه اجرا می‌شوند و ترافیک خروجی را به‌صورت پویا تولید می‌کنند:

1. یک **دروازه خروجی (`egress gateway`)** (Envoy/Squid) همراه با فهرست مجاز دامنه + ثبت کامل درخواست‌ها مستقر کنید.
2. دسترسی خروجی مستقیم به اینترنت را از پادهای اجراکننده عامل مسدود کنید.
3. پیش از افزودن مقصدهای خروجی جدید، تایید انسانی (`Intent Gate`، فصل ۸) را الزامی کنید.
4. لاگ‌های خروجی را با تله‌متری پرامپت/ابزار در `SIEM` همبسته کنید.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- [Application Security Standards - دفترچه عملیات ترافیک خروجی هوش مصنوعی](https://appsecuritystandards.org/blog/ai-workloads-in-kubernetes-a-security-implementation-playbook)

**راهنمای پیاده‌سازی (همین راهنما)**
- [دروازه نیت (Intent Gate)](08-agentic-ai-security.md#دروازه-قصد-intent-gate) (فصل ۸)
- [داده‌های مورد نیاز برای تله‌متری](10-monitoring-soc-ir.md#دادههای-مورد-نیاز-برای-تلهمتری) (فصل ۱۰)

## سرورهای MCP روی Kubernetes

هنگامی که سرورهای ابزار `MCP` به‌عنوان بار کاری خوشه (سایدکارها یا `Deployment`های مستقل) اجرا می‌شوند، همان مدل جداسازی سرویس‌های استنتاج را به‌همراه کنترل‌های ویژه `MCP` از [فصل ۷](07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) اعمال کنید:

| ریسک | کنترل |
|---|---|
| سرور MCP دارای `ClusterRole` | فضای نام اختصاصی؛ بدون `cluster-admin`؛ `RBAC` محدود به API مورد نیاز فقط |
| ایمیج MCP امضانشده | راستی‌آزمایی `cosign` با Kyverno (مشابه استنتاج) |
| تغییر ناگهانی طرح‌واره ابزار (rug-pull) در زمان اجرا | دروازه MCP سایدکار با `tools/list` پین‌شده با هش؛ ثبت تغییرات طرح‌واره در SIEM |
| سایدکار MCP سایه (Shadow) | رد پذیرش برای نام‌های ثبت‌نشده کانتینر MCP؛ فهرست مجاز در Kyverno |
| ترافیک خروجی از پاد MCP | سیاست شبکه `Default-deny`؛ هدایت HTTP ابزار از طریق دروازه خروجی |

مانیفست‌های خوشه را پیش از استقرار با یک بررسی کد منبع سرور MCP مانند `mcps-audit` جفت کنید (فصل ۱۲).

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- فهرست `OWASP MCP Top 10`: `MCP03`، `MCP09`

**راهنمای پیاده‌سازی (همین راهنما)**
- [امنیت پروتکل زمینه مدل (MCP)](07-llm-rag-security.md#امنیت-پروتکل-زمینه-مدل-mcp) (فصل ۷)
- [پیوست: مرجع آگاهی‌بخش دستورات ابزار](12-threat-control-tools-map.md#پیوست-مرجع-اطلاعرسان-دستورات-ابزارها) (فصل ۱۲)

## نگاشت به نقاط کنترل چرخه عمر

| نقطه کنترل چرخه عمر | کنترل Kubernetes |
|---|---|
| ۳ — بررسی امنیت و کیفیت | اسکن `IaC` برای مانیفست‌های خوشه؛ اسکن ایمیج‌های استنتاج |
| ۸ — تصمیم‌گیری انتشار | بررسی سیاست: مستندسازی سطح `NetworkPolicy` + `Kyverno` + `PSA` |
| ۹ — یکپارچگی و منشأ | امضای `Cosign` برای ایمیج/مصنوع مدل در موارد کاربردی؛ راستی‌آزمایی Kyverno هنگام پذیرش |
| ۱۰ — ذخیره‌سازی و پایش | استقرار دایجست امضاشده؛ فعال‌سازی تله‌متری زمان اجرا + GPU به سمت SOC |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- گزارش سفید `OpenSSF MLSecOps` (2025): هم‌ترازی چرخه عمر استقرار/پایش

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
| گزارش سفید OpenSSF Secure MLOps | https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf |
| کنسول KubeStellar (داشبورد چندخوشه‌ای MLSecOps) | https://github.com/kubestellar/console |

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- نشانی‌های بالادستی در جدول (vLLM، KServe، Kyverno، گزارش سفید OpenSSF)

**راهنمای پیاده‌سازی (همین راهنما)**
- [نقشه بازار ابزارهای تجاری](12-threat-control-tools-map.md#نقشه-بازار-ابزارهای-تجاری) (فصل ۱۲) برای زمینه گسترده‌تر ابزارها

**نکات عملیاتی و دامنه**
- *نمایه ابزارها جنبه آگاهی‌بخش دارد - به معنای تایید نیست؛ تناسب را با مدل تهدید خود ارزیابی کنید*

## چک‌لیست حداقل خط مبنا (محیط عملیاتی سطح ۲)

- [ ] فضاهای نام اختصاصی با `PSA` سطح `restricted` (`runAsNonRoot`، `seccompProfile`، `readOnlyRootFilesystem`، بدون `host*`/`hostPort`/`procMount: Unmasked`) — راستی‌آزمایی از طریق [`policies/k8s/`](../policies/fa/k8s-README.md)
- [ ] `NetworkPolicy` رد پیش‌فرض + ترافیک ورودی فقط از طریق دروازه (بدون `LoadBalancer`/`NodePort`/`externalIPs` خام)
- [ ] Kyverno (یا OPA) ایمیج‌های امضانشده/پین‌نشده (`@sha256:`) و پرچم `--trust-remote-code` را در فضاهای نام عملیاتی مسدود می‌کند
- [ ] پادهای استنتاج: کاربر غیرریشه، حذف تمام قابلیت‌ها (`ALL`)، مقدار `automountServiceAccountToken: false`، محدودیت مشخص `resources.limits.memory`، و دریافت Secretها از طریق External Secrets/`secretKeyRef`
- [ ] vLLM/KServe محافظت‌شده با مقدار غیرخالی `VLLM_API_KEY` یا OAuth در دروازه
- [ ] راهبرد جداسازی GPU مستند شده است (MIG یا گره‌های اختصاصی برای مستأجران حساس)
- [ ] قواعد زمان اجرا برای سوءاستفاده از GPU و استخراج رمزارز فعال است
- [ ] فقط ایمیج‌های امضاشده و پین‌شده با دایجست که به `Evidence Pack` متصل هستند مستقر می‌شوند

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- استانداردهای امنیت پاد Kubernetes؛ راستی‌آزمایی cosign با Kyverno

**راهنمای پیاده‌سازی (همین راهنما)**
- [سطح ۲: عملیاتی](14-maturity-roadmap.md#سطح-۲-عملیاتی) (فصل ۱۴)
- موارد [چک‌لیست حداقل خط مبنا](#چکلیست-حداقل-خط-مبنا-محیط-عملیاتی-سطح-۲) در بالا

## اصل عملی

Kubernetes امنیت **محل** اجرای مدل را تامین می‌کند؛ MLSecOps امنیت **چیستی** آنچه اجرا می‌شود و **مجاز بودن یا نبودن** ارتقای آن را تامین می‌کند. مقاوم‌سازی خوشه بدون کنترل‌های یکپارچگی چرخه عمر و تصمیم‌های انتشار ناقص است — و مدل‌های امضاشده‌ای که در فضاهای نام کاملاً باز مستقر شوند نیز به‌همان اندازه ناامن هستند.

### مراجع / نگاشت منابع

**چارچوب‌ها و استانداردها**
- گزارش سفید `OpenSSF MLSecOps` (2025): یکپارچگی زیرساخت + چرخه عمر

**راهنمای پیاده‌سازی (همین راهنما)**
- [مدل تصمیم‌گیری انتشار](06-pipeline.md#مدل-تصمیمگیری-انتشار) (فصل ۶)
- [معماری مرجع](#معماری-مرجع) (همین فصل)

## خلاصه عملی

1. استنتاج را در فضاهای نام اختصاصی با `RBAC` کمترین دسترسی ایزوله کنید.
2. ترافیک شبکه را به‌صورت پیش‌فرض رد کنید؛ استنتاج را فقط از طریق یک دروازه هوش مصنوعی (AI gateway) در دسترس قرار دهید.
3. راستی‌آزمایی `cosign` را هنگام پذیرش برای فضاهای نام عملیاتی اعمال کنید.
4. برای vLLM، از الگوهای `production-stack` برای کلیدهای API و Secretها استفاده کنید — هرگز کلیدها را در git کامیت نکنید.
5. حافظه GPU و استنتاج اشتراکی را به‌عنوان یک تهدید درجه یک در نظر بگیرید (LeftoverLocals، `KV cache`).
6. کنترل‌های خوشه را برای هر مصنوع ارتقایافته با رکوردهای `Evidence Pack` جفت کنید.

### مراجع / نگاشت منابع

**راهنمای پیاده‌سازی (همین راهنما)**
- [کارت معماری LLM خودمیزبان E.1.3](17-appendix-e-implementation-reference.md#e13-llm-خودمیزبان-vllmkserve-روی-kubernetes) (فصل ۱۷)؛ بخش‌های بالا در همین فصل
- [پیوست E.7.3 — مثال عملی پلتفرم مدل خودمیزبان](17-appendix-e-implementation-reference.md#e73-مثال-c-پلتفرم-مدل-خودمیزبان-vllmkserve-روی-kubernetes) (پذیرش + سرویس‌دهی + جداسازی KV/GPU)
