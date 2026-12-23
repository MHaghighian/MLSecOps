# یادداشت‌های انتشار (Release Notes)

انتشارهای رسمی: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

---

## v2.0.1 — 2026-12-23

**بازنویسی کامل و روان مستندات فارسی + ساده‌سازی README و گردش‌کارهای CI** — نسخهٔ اصلاحی (`patch`) شامل بازنویسی حرفه‌ای و طبیعی نثر تمام ۴۶ فایل فارسی، حذف جداول تکراری مقایسه در `README` سه زبان (با حفظ دیاگرام‌های تصویری اختصاصی هر زبان) و ساده‌سازی اکشن‌های مخزن.

**DOI:** مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (DOI نسخه پس از ثبت در Zenodo به‌روزرسانی می‌شود)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) |
| سایت مستندات (EN / FA / ZH) | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word / PDF | پیوست‌شده از طریق گردش‌کار Handbook Artifacts روی تگ‌های انتشار (یا `python scripts/build-docx.py --render-mermaid --lang all --pdf`) |

### نکات برجسته

- **بازنویسی روان و مهندسی ۴۶ فایل فارسی:** بازنویسی کامل ترجمه‌های خشک به نثر فارسی طبیعی در `README.fa.md`، `GETTING-STARTED.fa.md`، فصل‌های `01–17`، `TABLE-OF-CONTENTS.md`، `references/fa/`، `policies/fa/`، `schemas/fa/`، `scripts/` و `i18n/fa/` با حفظ کامل لینک‌ها، انکرها، بلوک‌های کد و نمودارهای `Mermaid`.
- **یکدست‌سازی READMEهای سه‌زبانه:** حذف دو جدول تکراری مقایسه و نگه‌داشتن دیاگرام‌های تصویری بومی‌شده به‌همراه ارجاع مستقیم به `STANDARDS-ALIGNMENT.md` و `AARM-ALIGNMENT.md`.
- **ساده‌سازی CI:** حذف `dco.yml` و `docs-check.yml` و به‌روزرسانی `CONTRIBUTING.md` و `DCO.md` (با حفظ `pages.yml`، `handbook-artifacts.yml`، `release.yml` و `dependency-audit.yml`).

---

## v2.0.0 — 2026-11-29

**خط مبنای اصلی ISO/IEC 27090:2026 + پروفایل انطباق `MLS-*` + `in-toto` / DSSE / Witness / Archivista + پیش‌آموزش (`E.1.8`) + اسکنر ایستا و بنچمارک کنترل‌شده** — این نسخه استاندارد **ISO/IEC 27090:2026** را به‌عنوان خط مبنای فنی اصلی امنیت هوش مصنوعی تثبیت می‌کند و پروفایل انطباق قابل راستی‌آزمایی ماشینی `MLS-*` (`Levels 1–3` شامل `MLS-AG-03`) را با نگاشت‌های بندبه‌بند (`OWASP AISVS v1.01 & 1.02-dev C1–C12 + Appendix C`، `CSA MAESTRO L1–L7`، `ISO/IEC 42001`، `NIST AI RMF` و `MITRE ATLAS`) معرفی می‌کند. همچنین کنترل‌های جزئی AISVS را در اسکیما، قواعد Rego و اسکن MCP (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`) یکپارچه می‌سازد، بسته‌های شواهد را در قالب `in-toto` Statement v1 و **DSSE (`application/vnd.in-toto+json`)** کنار گردش‌کارهای منشأ **Witness** و **Archivista** بسته‌بندی می‌کند، پوشش خوشه‌های پیش‌آموزش توزیع‌شده و RLHF/DPO (`Appendix E.1.8`) را می‌افزاید و اسکنر ایستای سخت‌سازی‌شده `scripts/ai_security_scan.py` به‌همراه بنچمارک قطعی `scripts/eval_benchmark.py` را ارائه می‌دهد.

**DOI:** مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (DOI نسخه پس از ثبت در Zenodo به‌روزرسانی می‌شود)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |
| مارک‌داون / اسکیماها / خط‌مشی‌ها / مراجع / اسکریپت‌ها | `chapters-en/`، `schemas/`، `policies/`، `references/`، `scripts/`، `tests/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word / PDF | پیوست‌شده از طریق گردش‌کار Handbook Artifacts روی تگ‌های انتشار (یا `python scripts/build-docx.py --render-mermaid`) |

### نکات برجسته

- **ارتقای ISO/IEC 27090:2026 به استاندارد اصلی:** تهدیدها، آسیب‌پذیری‌ها، مصالحه‌ها (`Clauses 5–7`، `Annexes A–C`) و فصل‌ها عمدتاً با ISO/IEC 27090:2026 هم‌راستا شده‌اند، ضمن آنکه OWASP AI Exchange به‌عنوان یک مرجع مکمل پیاده‌سازی متن‌باز معرفی شده و بخش شفاف مقایسه چارچوب‌ها و محدودیت‌ها به `README.md` افزوده شده است.
- **پروفایل انطباق رسمی (`MLS-*`) و یکپارچه‌سازی OWASP AISVS (`v1.01` / `1.02-dev`) (`references/STANDARDS-ALIGNMENT.md`):** شناسه‌های کنترل سطوح ۱ تا ۳ (`MLS-CP-*`، `MLS-DT-*`، `MLS-SC-*`، `MLS-AG-01`–`03`، `MLS-RT-*`، `MLS-TR-*`) که با JSON Schema و Rego اعمال می‌شوند (بازآزمایی ایمنی پس از کوانتیزه‌سازی `C3.2.2`، بررسی هک پاداش RL `C3.5.2`، وقفه زمانی Fail-Closed در PDP `C9.5.8`، مهارت‌های قفل‌شده/پین‌شده `C9.3.10`–`14`، فراداده تغییرناپذیر ACL در RAG `C8.1.2`، قرنطینه ناهنجاری Embedding `C8.2.2`، پیکربندی راه‌اندازی مقید MCP `C10.4.22`، درخواست داده Elicitation بدون راز `C10.4.18` و توکن‌های مقید به فرستنده `C10.3.5`). همچنین جداول بندبه‌بند برای `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`، `CSA MAESTRO (L1–L7)`، `MITRE ATLAS`، `ISO/IEC 42001` و `NIST AI RMF` ارائه شده است.
- **`in-toto` v1، DSSE، Witness و Archivista (`schemas/` + `policies/witness/` + `references/INTOTO-WITNESS-ARCHIVISTA.md`):** شامل `mlsecops-attestation.v1.schema.json`، `dsse-envelope.v1.schema.json`، پرچم‌های `--emit-intoto` / `--emit-dsse`، ابزار کمکی DSSEv1 PAE، قالب خط‌مشی Base64 OPA Rego در Witness (`git`، `material`، `product`، `command-run`) و الگوهای منشأ GraphQL/آپلود در Archivista خصوصی.
- **پیش‌آموزش توزیع‌شده و هم‌راستاسازی (`Appendix E.1.8`):** دامنه `Pretraining-Distributed` و `trainingClusterConfig` که جداسازی فابریک جمعی (`NCCL`/`RoCE`)، گواهی‌دهی کارگران (workers)، چک‌پوینت‌های میانی امضاشده، منشأ ترجیحات RLHF/DPO، برش گرادیان (gradient clipping)، راستی‌آزمایی ضد هک مدل پاداش و دروازه‌های اعتبارسنجی SFT-به-DPO را اعمال می‌کند.
- **اسکنر ایستای تعمیق‌یافته، دروازه‌های K8s/Rego و بنچمارک کنترل‌شده (`scripts/eval_benchmark.py`):** پیاده‌سازی ماشین مجازی پشته/حافظه Pickle (`CVE-2025-10157`)، بررسی‌های مغایرت/CRC فایل ZIP (`CVE-2025-1945`/`CVE-2025-10156`)، بررسی SSTI کراندار کلید-مقدار GGUF (`CVE-2024-34359`)، پیمایش varint در ONNX (`CVE-2024-5187`)، بررسی‌های Unicode/NFKC/SSRF/MCP09/`$ref`/عمق/درخواست داده Elicitation (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`)، فایل سخت‌سازی‌شده `policies/k8s/inference_workload.rego` و ارزیابی کنترل‌شده تکرارپذیر (`12/12` نرخ تشخیص، `0/6` مثبت کاذب، `7/7` دقت خط‌مشی).
- **نسخه‌های چندزبانه (فارسی + چینی ساده‌شده):** راهنماهای کامل و هم‌تراز در `chapters-fa/` / `chapters-zh/`، فایل‌های `README.fa.md` / `README.zh.md`، مستندات پروژه در `i18n/` و GitHub Pages چندزبانه MkDocs (پیش‌فرض انگلیسی).

---

## v1.4.0 — 2026-11-25

**هویت مدل مرجع + خط‌مشی-به‌عنوان-کد + اسکیمای بسته شواهد + اسکنر ایستا** — این نسخه پروژه را به‌عنوان **مدل مرجع و راهنمای عملی MLSecOps** مستقل جایگاه‌یابی می‌کند، اسکیماهای بسته شواهد CycloneDX 1.6/1.7 (`schemas/`)، خط‌مشی‌های OPA/Conftest (`policies/` + `policies/k8s/`) و یک اسکنر ایستای هدر مدل/MCP بدون وابستگی خارجی (`scripts/ai_security_scan.py` + `tests/`) را می‌افزاید، ابطال پشتیبان/اسنپ‌شات پایگاه داده برداری و Docker Model Runner (`E.1.7`) را مستند می‌کند، راستی‌آزمایی اسکیما/Conftest/QA در CI و تولید آرتیفکت‌های انتشار DOCX/PDF را خودکار می‌سازد و مستندات، پیوندها و نمودارها را در سراسر مخزن هم‌راستا می‌کند.

**DOI:** مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (DOI نسخه پس از ثبت در Zenodo به‌روزرسانی می‌شود)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.4.0.zip) |
| مارک‌داون / اسکیماها / خط‌مشی‌ها / اسکریپت‌ها | `chapters-en/`، `schemas/`، `policies/`، `scripts/`، `tests/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word / PDF | پیوست‌شده از طریق گردش‌کار Handbook Artifacts روی تگ‌های انتشار (یا `python scripts/build-docx.py --render-mermaid`) |

### نکات برجسته

- **هویت مدل مرجع:** چارچوب‌بندی یکپارچه و `Operational & scope notes` در سراسر `README.md`، `GETTING-STARTED.md`، `GOVERNANCE.md`، `DESIGN.md`، `SECURITY.md`، `CITATION.cff`، `mkdocs.yml` و فصل ۱ تا فصل ۱۷ (`promotion/` خارج از دامنه حذف شد؛ دارایی‌های Search Console به زیر `.github/seo/` منتقل شدند)
- **بسته شواهد ماشین‌خوان (`schemas/`):** JSON Schema استاندارد Draft 2020-12 (`CycloneDX 1.6`/`1.7`، محدودیت‌های شرطی `Managed-API` در برابر خودمیزبان و `Agentic-MCP`، `dataProvenance`، `localRunnerConfig`، `runtimeTelemetry`) + بسته‌های نمونه `Agentic-MCP` و `Managed-API`
- **خط‌مشی-به‌عنوان-کد اجرایی OPA/Conftest (`policies/`):** قواعد fail-closed (اتصال به هش/Digest SHA-256 برای `CP4`/`CP7`/`CP8`/`CP9`، مقادیر کمّی `agentMisalignmentScore`/`redTeamPhasesCompleted`، هش‌های مؤلفه CycloneDX، `MCP09`/SSRF/متن ساده/`ASI02`/`ASI06`/`ASI07` `delegationDepthMax`) + سخت‌سازی سرویس‌های (بارهای کاری) استنتاج و `Service` کوبرنتیز (`policies/k8s/`) راستی‌آزمایی‌شده با `conftest verify`
- **اسکنر ایستای مدل و MCP بدون وابستگی (`scripts/ai_security_scan.py` + `tests/`):** اسکن Unicode/Bidi و NFKC با حفظ ZWNJ، مسموم‌سازی ابزار MCP، اجراگرهای بدون پین (`npx`/`uvx`/`bunx`/`pnpx`/`pipx`/`docker`)، پین‌کردن متعارف SHA-256 برای `tools/list`، پیاده‌سازی ماشین مجازی پشته+حافظه با `pickletools` (`CVE-2025-10157`)، فایل‌های چندریختی/تفاوت‌های LFH/ناهنجاری‌های CRC-32 در ZIP (`CVE-2025-1945`/`CVE-2025-10156`)، پیمایش کراندار کلید-مقدار GGUF (`CVE-2024-34359`)، پیمایش ONNX با varint (`CVE-2024-5187`)، آرایه‌های شیء `.npy` در NumPy و یکپارچگی آفست Safetensors
- **به‌روزرسانی‌های پوشش فنی:** ابطال پشتیبان/اسنپ‌شات پایگاه داده برداری (فصل ۴/فصل ۷)، کارت‌های OCI مربوط به Docker Model Runner (`Ch.5` / `E.1.7` / `Ch.12` / `Ch.16`)، نگاشت YAML↔JSON در `E.4` و اصلاحات سخت‌گیرانه حالت تاریک Mermaid/پیوندها/نمودارها
- **CI و یکپارچگی انتشار:** Conftest قفل‌شده با هش (Digest) SHA-256 (`v0.71.1`)، بررسی‌های اسکیما و `scripts/verify_repo.py` در `docs-check.yml`، ممیزی وابستگی `pip-audit`، گردش‌کار پیش‌نویس-امن `handbook-artifacts.yml` و اسکریپت گسترش‌یافته `generate_release_manifest.py`

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.3.0 — 2026-10-22

**پروفایل سایبری هوش مصنوعی NIST + یکپارچگی** — نگاشت مضامین Secure از NIST IR 8596 (iprd) در سراسر حاکمیت، زنجیره تأمین، NHI، SOC/IR؛ یکسان‌سازی عبارت‌بندی دروازه انتشار (CP 4/7/8 + یکپارچگی CP9)؛ نشان‌های OpenSSF Passing / baseline-2؛ غیرفعال‌سازی Dependabot.

**DOI:** مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (DOI نسخه پس از ثبت در Zenodo به‌روزرسانی می‌شود)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.3.0.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- گزیده‌های پروفایل سایبری هوش مصنوعی NIST IR 8596 (Secure) نگاشت‌شده در فصل‌های ۵ / ۸ / ۱۰ / ۱۱ / ۱۵
- تصمیم‌های انتشار در CP 4, 7, 8؛ نقطه بازرسی اجباری یکپارچگی در CP 9 (جدا نگه داشته شده)
- اصطلاحات + مسیرهای نقشی Getting Started؛ خط مبناهای Level 1 در برابر Level 2+؛ ترتیب E.2 + نمونه پرشده بسته شواهد
- شفاف‌سازی تفاوت NeMo Guardrails در برابر Llama Guard در برابر Hub LlamaGuard7B (فصل ۱۲)
- نشان‌های OpenSSF Best Practices Passing + baseline-2؛ حذف Dependabot

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.2.1 — 2026-08-15

**بازگردانی نمودارها** — بازگردانی بلوک‌های درون‌خطی Mermaid از `assets/diagrams/source/*.mmd` در کنار تصاویر جایگزین PNG (۲۹ نمودار)؛ فعال‌سازی رندر Mermaid در GitHub Pages با MkDocs. نمودارهای `_10`–`_21` پیوست E همچنان SVG/PNG-محور باقی می‌مانند.

**DOI:** [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241) · DOI مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (همیشه به آخرین نسخه ارجاع می‌دهد)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.1.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- بازگردانی ۲۹ نمودار درون‌خطی Mermaid از `assets/diagrams/source/*.mmd`
- حفظ PNG زیر هر نمودار برای اطمینان‌پذیری در گیت‌هاب و Word
- رندر Mermaid در صفحات MkDocs (`mermaid@10` + اسکریپت مقداردهی اولیه)
- نمودارهای `_10`–`_21` مثال‌های A–D پیوست E به‌صورت SVG/PNG-محور باقی می‌مانند

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.2.0 — 2026-08-15

**سخت‌سازی امنیت در طراحی مثال C** — تعمیق پلتفرم سروینگ خودمیزبان (Self-hosted) در پیوست E با کنترل‌های مستند (مجوزدهی دروازه، مرز اعتماد کش پیشوند، پذیرش fail-closed، دقت MIG/MPS/LeftoverLocals) و نمودارهای بازتولیدشده.

**DOI:** [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726) · [record](https://zenodo.org/records/21946726) (DOI مفهومی [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) همیشه به آخرین نسخه ارجاع می‌دهد)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.0.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- مثال C: احراز هویت caller→engine + مجوزدهی دروازه؛ کلید موتور ≠ PEP مستأجر
- کش پیشوند: `cache_salt` **پایدار** و بازنویسی‌شده توسط دروازه (vLLM ≥ 0.9.0 / CVE-2025-46570)؛ حذف salt ⇒ اشتراک‌گذاری سراسری
- فهرست سفید Safetensors؛ ModelScan برای فرمت‌های قدیمی؛ Kyverno fail-closed + HA
- عبارت‌بندی MIG در کوبرنتیز در برابر VM؛ نبودن MPS به‌عنوان جداسازی؛ نکته فنی NVIDIA در LeftoverLocals
- بازتولید نمودارهای `_16`–`_18` مثال C

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.3 — 2026-07-26

**امنیت کش KV** — بخش جدید فصل ۷ درباره حریم خصوصی کش KV در استنتاج (بازسازی در برابر کانال جانبی)، `CAG` و کنترل‌های نوظهور رده KV-Cloak؛ پیوند سایت نگه‌دارنده [mhsec.me](https://mhsec.me) در سایت مستندات.

**DOI:** [10.5281/zenodo.21611010](https://doi.org/10.5281/zenodo.21611010) · [record](https://zenodo.org/records/21611010)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.3.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| نگه‌دارنده | https://mhsec.me |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- مقدمه کش KV + کلاس‌های تهدید (بازسازی مستقیم / PromptPeek) + جدول بلوغ کنترل
- برخورد با `CAG` به‌عنوان KV حساس ماندگار؛ خط مبنا = جداسازی مستأجر + پاک‌سازی
- پیوند اجتماعی/صفحه اصلی مستندات به mhsec.me

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.2 — 2026-07-25

**امنیت در طراحی + معماری تزریق پرامپت** — دفاع‌های تزریق پرامپت در سطح طراحی L0–L3؛ پیش‌فرض‌های امنیت در طراحی (Secure by Design) در فصل‌های ۱، ۴، ۷ و ۸ ([PR #5](https://github.com/MHaghighian/MLSecOps/pull/5))؛ برچسب‌های بلوغ ابزار؛ اصلاح میزبان Pages/نقشه سایت پس از تغییر نام حساب.

**DOI:** [10.5281/zenodo.21575124](https://doi.org/10.5281/zenodo.21575124) · [record](https://zenodo.org/records/21575124)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.2.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- امنیت در طراحی: فرض تزریق، مجوزدهی خارج از مدل، عایق‌سازی اعتبارنامه، RLS برداری درون‌مستأجری، رندر بدون خروج داده (EchoLeak / `CVE-2025-32711`)، هویت نیابتی/NHI عامل
- دفاع‌های تزریق پرامپت L0–L3 (فیلترها → Dual-LLM / CaMeL / الگوهای سبک IFC)
- برچسب‌های بلوغ ابزار (`Mature` / `Emerging` / `Research/Lab`) در فصل‌های ۱۱–۱۲
- ارجاع URLهای GitHub Pages به `mhaghighian.github.io`

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.1 — 2026-07-16

**بازبینی انجمن + بازگردانی قالب Issue #1** — اصلاحات استناد و محتوا از [PR #3](https://github.com/MHaghighian/MLSecOps/pull/3)؛ بازگردانی بلوک‌های `References / Source mapping` به ازای هر بخش؛ PDF/DOCX دیگر به انتشارها پیوست نمی‌شوند.

**DOI:** [10.5281/zenodo.21399100](https://doi.org/10.5281/zenodo.21399100) · [record](https://zenodo.org/records/21399100)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.1.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |
| Word (اختیاری) | `python scripts/build-docx.py --render-mermaid` |

### نکات برجسته

- بازگردانی بلوک‌های `### References / Source mapping` مربوط به Issue #1 (با حفظ شناسه‌های اصلاح‌شده از PR #3)
- بازبینی انجمن: اصلاحات استناد ATLAS/OWASP، شفاف‌سازی‌های دامنه و بسته شواهد
- صفحه هم‌راستاسازی AARM؛ حذف GUIDE-SUMMARY از سایت عمومی
- انتشارها فقط کد منبع + سایت مستندات را ارائه می‌کنند (بدون PDF/DOCX ازپیش‌ساخته)

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.0 — 2026-07-11

**DOI:** [10.5281/zenodo.21302157](https://doi.org/10.5281/zenodo.21302157) · [record](https://zenodo.org/records/21302157)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.0.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |

### نکات برجسته

- **قرارداد ردیابی‌پذیری** (فصل ۱۵) — چهار دسته محتوا: چارچوب‌ها، راهنمای پیاده‌سازی، دیدگاه نویسنده، نوظهور/پژوهشی
- **`References / Source mapping`** روی هر بخش اصلی (`##`) در فصل‌های ۱ تا ۱۷
- **OWASP AI Exchange** — رده‌بندی تکمیلی و پیوندهای ماندگار در نقاط هم‌راستایی موضوعات (نه یک کپی کامل)
- **فصل ۱** — ارزش پیشنهادی برای خواننده، راهنما در یک نگاه، موقعیت‌یابی Exchange
- ممیزی نگاشت **MITRE ATLAS** و همگام‌سازی پیوست B
- **فصل ۱۳** — افزودن CVE-2025-68664 به مطالعه موردی سریال‌زدایی LangChain

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).

---

## v1.0.1 — 2026-07-05

**انتشار بایگانی Zenodo** — محتوای راهنمای یکسان با v1.0.0.

**DOI:** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781) · [Zenodo record](https://zenodo.org/records/21206781)

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.1.zip) |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |

---

## v1.0.0 — 2026-07-05

**MLSecOps Practical Reference Guide** — نخستین انتشار پایدار.

### دانلودها

| فرمت | پیوند |
|--------|------|
| کد منبع (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.0.zip) — تولیدشده به‌صورت خودکار توسط گیت‌هاب |
| مارک‌داون | `chapters-en/` در این مخزن |
| سایت | https://mhaghighian.github.io/MLSecOps/ |

یادداشت تاریخی: نسخه v1.0.0 همچنین فایل‌های اختیاری DOCX/PDF را منتشر کرد؛ از **v1.1.1** به بعد، ویرایش‌های چاپی به‌صورت محلی با `scripts/build-docx.py` ساخته می‌شوند.

### نکات برجسته

- ده **نقطه کنترل** چرخه عمر و مدل **تصمیم انتشار** (فصل ۶)
- LLM، RAG، عامل، MCP، Shadow AI، SOC و حاکمیت (فصل‌های ۷ تا ۱۱)
- نگاشت تهدید / کنترل / ابزار (فصل ۱۲)
- مطالعات موردی و نقشه راه بلوغ (فصل‌های ۱۳ تا ۱۴)
- چک‌لیست‌های محیط تولید و پیوست‌ها (فصل ۱۵)
- مرجع استقرار کوبرنتیز (فصل ۱۶)
- **پیوست E:** مرجع پیاده‌سازی — کارت‌های معماری، قالب‌ها، دفترچه‌های راهنما

### ارجاع‌دهی (Citation)

به [CITATION.cff](../../CITATION.cff) یا بخش **Cite this work** در [README.md](../../README.fa.md) مراجعه کنید.

تاریخچه کامل تغییرات: [CHANGELOG.md](CHANGELOG.md).
