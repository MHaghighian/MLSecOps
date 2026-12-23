# انتشار مدل مرجع و راهنمای عملی MLSecOps

چک‌لیست نگه‌دارندگان برای انتشار **v2.0.0** و نسخه‌های بعدی.

**انتشار کنونی:** v2.0.0 (2026-11-27)

نسخه‌های ازپیش‌ساخته **DOCX** (و **PDF** در صورت موفقیت تبدیل) به‌صورت خودکار توسط گردش‌کار **Handbook Artifacts** (`.github/workflows/handbook-artifacts.yml`) هنگام ارسال (push) یک تگ `v*.*.*` یا اجرای دستی همان گردش‌کار (`workflow_dispatch`) پیوست می‌شوند. خوانندگان همچنان در صورت نیاز می‌توانند به‌صورت محلی با `scripts/build-docx.py --render-mermaid` بسازند.

### یکپارچگی انتشار (الزامی برای انتشارهای رسمی جدید)

1. ترجیحاً در صورت پیکربندی GPG، از یک تگ **امضاشده و توضیح‌دار** استفاده کنید: `git tag -s vX.Y.Z -m "…"`.  
2. فایل `SHA256SUMS` را برای درخت تگ‌شده تولید کنید:

```bash
python scripts/generate_release_manifest.py -o SHA256SUMS
```

3. مانیفست را امضا کنید (GPG نگه‌دارنده **یا** cosign در گردش‌کار Create Release):

```bash
gpg --detach-sign -a SHA256SUMS
# → SHA256SUMS.asc
```

4. فایل `SHA256SUMS` + امضا را به انتشار گیت‌هاب پیوست کنید.  
5. خوانندگان مطابق [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md) راستی‌آزمایی می‌کنند.

گردش‌کار **Create Release** هنگام انتشار، `SHA256SUMS` و یک امضای بدون کلید cosign تولید می‌کند.

---

## چک‌لیست انتشار v2.0.0

### پیش از انتشار (محتوا و راستی‌آزمایی)

- [x] ارتقای `ISO/IEC 27090:2026` به استاندارد اصلی، پروفایل انطباق `MLS-*` (`references/STANDARDS-ALIGNMENT.md`)، `in-toto` v1 / DSSE / Witness / Archivista (`schemas/`، `policies/witness/`، `references/INTOTO-WITNESS-ARCHIVISTA.md`)، `Pretraining-Distributed` (`E.1.8`)، اسکنر سخت‌سازی‌شده `scripts/ai_security_scan.py` و بنچمارک کنترل‌شده (`scripts/eval_benchmark.py` / `references/EVALUATION-BENCHMARK.md`)
- [x] همگام‌سازی رشته‌های نسخه به `v2.0.0` (`CITATION.cff`، `mkdocs.yml`، `.github/prepare_pages.py`، مستندات، فصل‌ها)
- [ ] اجرای `python scripts/verify_repo.py --require-conftest --with-mkdocs` و تأیید نبود هیچ یافته (0 findings) در `ai_security_scan.py` پیش از تگ‌گذاری

### گیت (Git)

- [ ] ارسال (push) شاخه `main` با کامیت‌های امضاشده با DCO (`git push origin main`)
- [ ] `git tag -s v2.0.0 -m "MLSecOps Reference Model & Practical Guide v2.0.0"`
- [ ] `git push origin v2.0.0`

### انتشار گیت‌هاب (GitHub Release)

1. ایجاد انتشار از تگ **v2.0.0** (فایل‌های یکپارچگی از طریق گردش‌کار Create Release و فایل‌های DOCX/PDF کتابچه راهنما از طریق گردش‌کار Handbook Artifacts به پیش‌نویس پیوست می‌شوند)
2. عنوان: **MLSecOps v2.0.0 — MLSecOps Reference Model & Practical Guide**
3. متن: [releases/v2.0.0-RELEASE-BODY.md](v2.0.0-RELEASE-BODY.md)
4. راستی‌آزمایی `SHA256SUMS` + `SHA256SUMS.sigstore.json` و فایل‌های کتابچه روی پیش‌نویس انتشار، سپس کلیک روی **Publish release**.

### زنودو (Zenodo)

1. ثبت خودکار از طریق وب‌هوک GitHub هنگام انتشار عمومی
2. همگام‌سازی DOI نسخه در README / CITATION پس از ثبت رکورد جدید

### پس از انتشار

- [ ] راستی‌آزمایی GitHub Pages (Mermaid + PNG)
- [ ] تأیید URL انتشار

---

## سئو گیت‌هاب (کشف‌پذیری)

بر اساس بهترین رویه‌های نمایه‌سازی گیت‌هاب و گوگل. یک بار برای هر مخزن اعمال شود؛ پس از انتشارهای بزرگ بازبینی شود.

### ۱. نام مخزن

| کنونی | وضعیت |
|---------|--------|
| `MLSecOps` | خوب — کوتاه، خوانا، کلیدواژه اصلی با برند پروژه مطابقت دارد |

تغییر نام ندهید مگر آنکه برندینگ تغییر کند. عنوان کامل **MLSecOps Reference Model & Practical Guide** در README، Pages و انتشارها قرار دارد.

### ۲. بخش About (تنظیمات ← عمومی / Settings → General)

در **Description** کپی‌پیست کنید (با کلیدواژه اصلی آغاز می‌شود؛ حدود ۱۲ واژه):

```text
MLSecOps Reference Model & Practical Guide — open-source AI and ML security architecture.
```

**وب‌سایت:**

```text
https://mhaghighian.github.io/MLSecOps/
```

### ۳. موضوعات (Settings → General → Topics)

همه را اضافه کنید (گیت‌هاب تا ۲۰ مورد اجازه می‌دهد):

```text
mlsecops
ai-security
llm-security
machine-learning-security
devsecops
mlops-security
cybersecurity
owasp
secure-ai
rag-security
agentic-ai
supply-chain-security
nist-ai-rmf
mitre-atlas
open-source
documentation
kubernetes
```

### ۴. README (انجام‌شده در مخزن)

- [x] پاراگراف آغازین غنی از کلیدواژه (`MLSecOps`، AI security، LLM، RAG، DevSecOps)
- [x] جدول پیوندهای رسمی (Pages، مخزن، انتشار، DOI)
- [x] بخش‌های موضوعات تحت پوشش + پرسش‌های متداول
- [x] متن جایگزین توصیفی تصاویر
- [x] یادداشت اشتراک‌گذاری / بک‌لینک برای معرفی پروژه

### ۵. GitHub Pages (نمایه‌سازی گوگل)

- [x] سایت زنده: https://mhaghighian.github.io/MLSecOps/
- [x] `site_description` در `mkdocs.yml` (توضیحات متا برای گوگل)
- [x] `robots.txt` + `sitemap.xml` هنگام استقرار Pages
- [x] مکانیزم تزریق تگ HTML برای Google Search Console (`inject_google_verification.py`)

#### راه‌اندازی Google Search Console

1. **نوع دارایی (Property type):** پیشوند URL (نه Domain)
2. **URL:** `https://mhaghighian.github.io/MLSecOps/`
3. **روش راستی‌آزمایی:** تگ HTML
4. گوگل چیزی شبیه به این نمایش می‌دهد:
   ```html
   <meta name="google-site-verification" content="YOUR_CODE_HERE" />
   ```
5. **فقط** `YOUR_CODE_HERE` (مقدار `content`) را در **یکی** از این مکان‌ها قرار دهید:
   - **گزینه A (توصیه‌شده):** GitHub → Settings → Secrets → Actions → `GOOGLE_SITE_VERIFICATION`
   - **گزینه B:** ویرایش `.github/seo/google-site-verification.code` (فقط خط اول) و push کردن
6. اجرای مجدد گردش‌کار **Deploy GitHub Pages** (یا push به `main`)
7. در Search Console روی **Verify** کلیک کنید
8. ثبت نقشه سایت: `https://mhaghighian.github.io/MLSecOps/sitemap.xml`
9. بازرسی URL ← صفحه اصلی ← **Request indexing**

توجه: نمی‌توانید `github.com/MHaghighian/MLSecOps` را به Search Console اضافه کنید (دامنه شما نیست). فقط از **URL مربوط به GitHub Pages** استفاده کنید.

### ۶. ستاره‌ها، دنبال‌کنندگان، فورک‌ها (اعتبار اجتماعی)

گیت‌هاب مخازن را تا حدی بر اساس تعامل رتبه‌بندی می‌کند. از طریق موارد زیر معرفی کنید:

| کانال | زاویه پست پیشنهادی |
|---------|---------------------|
| LinkedIn | راهنمای عملی MLSecOps — امنیت LLM/RAG/عامل + کنترل‌های چرخه عمر |
| Dev.to / Medium | پست آموزشی با پیوند به فصل ۷ یا پیوست E |
| Reddit | r/cybersecurity، r/MachineLearning، r/netsec (قوانین زیرانجمن را رعایت کنید) |
| جامعه OWASP | رشته‌های امنیت هوش مصنوعی / LLM Top 10 — به‌صورت هدفمند ارجاع دهید، نه اسپم |
| Hacker News | `Show HN: MLSecOps Practical Reference Guide` (یک بار، هنگام آمادگی) |
| GitHub Discussions | اعلام انتشار همراه با پیوند به Pages + کد منبع |

محتوای باکیفیت باعث جذب ستاره می‌شود؛ معرفی درست، دیده‌شدن آن را تقویت می‌کند.

### ۷. بررسی سئو پس از انتشار

پس از هر انتشار:

- [ ] به‌روزرسانی نشان نسخه و پیوندهای دانلود در README
- [ ] انتشار عمومی GitHub Release (تگ‌ها به نمایه‌سازی کمک می‌کنند)
- [ ] DOI نسخه Zenodo (پس از انتشار صادر شود؛ تا آن زمان به DOI مفهومی 10.5281/zenodo.21206780 استناد شود)
- [ ] درخواست مجدد نمایه‌سازی در Search Console برای صفحه اصلی Pages
- [ ] یک پست اطلاع‌رسانی با پیوند به Pages (نه فقط مخزن)

---

## شماره‌گذاری نسخه

| تگ | معنا |
|-----|---------|
| `v1.0.0` | نخستین انتشار عمومی پایدار (دامنه محتوا تثبیت شد) |
| `v1.1.0` | ردیابی‌پذیری به ازای هر بخش، ممیزی نگاشت، یکپارچه‌سازی Exchange، شفافیت مقدمه |
| `v1.1.1` | اصلاحات بازبینی انجمن، بازگردانی قالب Issue #1، بدون PDF/DOCX بسته‌بندی‌شده |
| `v1.1.2` | امنیت در طراحی (فصل‌های ۱/۴/۷/۸)، دفاع‌های PI سطوح L0–L3، برچسب‌های بلوغ ابزار |
| `v1.1.3` | امنیت کش KV (فصل ۷)، یادداشت‌های CAG/KV-Cloak، mhsec.me در سایت مستندات |
| `v1.2.0` | سخت‌سازی امنیت در طراحی مثال C (مجوزدهی، cache_salt، MIG/MPS/LeftoverLocals) |
| `v1.2.1` | بازگردانی نمودارهای درون‌خطی Mermaid + رندر Mermaid در MkDocs |
| `v1.3.0` | نگاشت پروفایل سایبری هوش مصنوعی NIST (IR 8596 iprd)، یکپارچگی دروازه انتشار/حریم خصوصی/ناوبری، OpenSSF baseline-2 |
| `v1.4.0` | هویت مدل مرجع و راهنمای عملی، اسکیماهای بسته شواهد CycloneDX 1.6/1.7 (`schemas/`)، خط‌مشی‌های OPA/Conftest (`CP4`/`CP7`/`CP8`/`CP9` + `policies/k8s/`)، اسکنر ایستای بدون وابستگی مدل/MCP (`scripts/ai_security_scan.py` + `tests/`)، ابطال DMR/پایگاه داده برداری، گردش‌کارهای سخت‌سازی‌شده CI/QA/انتشار |
| `v2.0.0` | خط مبنای اصلی ISO/IEC 27090:2026، پروفایل انطباق `MLS-*` + نگاشت‌های متقاطع OWASP AISVS/MAESTRO/ISO 42001/ATLAS، `in-toto` v1 + DSSE + Witness + Archivista، `Pretraining-Distributed` (`E.1.8`)، اسکنر تعمیق‌یافته pickle/GGUF/ZIP/ONNX/MCP09 و بنچمارک کنترل‌شده (`eval_benchmark.py`) |
| `v2.0.0` | تغییر مدل چرخه عمر یا تغییر ساختاری عمده |

هر انتشار را در [CHANGELOG.md](CHANGELOG.md) مستند کنید.

---

## ساخت Word/PDF (پیش‌فرض در CI؛ محلی اختیاری)

```bash
# From repository root
python scripts/build-docx.py --render-mermaid
# Output: dist/MLSecOps-Reference-Model-v2.0.0.docx
```

فرآیند ساخت از Pandoc با **قالب مرجع** Word (`scripts/templates/reference.docx`، یا دانلود خودکار از DOCX انتشار v1.0.0) استفاده می‌کند. فایل‌های PNG نمودارها از `assets/diagrams/` خوانده می‌شوند؛ PNGهای ناموجود را می‌توان از `assets/diagrams/source/*.mmd` با `--render-mermaid` رندر کرد. در صورت نیاز از Word یا Pandoc خروجی PDF بگیرید. فایل‌های باینری بزرگ را در `main` کامیت نکنید.

---

## پیش از انتشار عمومی (هر نسخه)

- [ ] عدم افزودن فصل جدید مگر آنکه برای نسخه فرعی/اصلی بعدی برنامه‌ریزی شده باشد
- [ ] بازبینی مسیرهای نقشی در [GETTING-STARTED.md](../../GETTING-STARTED.fa.md)
- [ ] به‌روزرسانی جدول نسخه‌های پشتیبانی‌شده در [SECURITY.md](../../SECURITY.md)
