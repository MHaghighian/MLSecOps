# طراحی — کنشگران و کنش‌ها

این مخزن یک **مدل مرجع، کتابچهٔ عملیاتی و نمونه‌های مرجع قابل اجرا** (طرحواره‌های JSON، سیاست‌های OPA/Conftest و ابزارهای کمکی راستی‌آزمایی ایستای فقط‌خواندنی) منتشر می‌کند، نه یک سرویس میزبانی‌شدهٔ زمان اجرا. سامانهٔ زیر خودِ پروژه است (تألیف، راستی‌آزمایی خودکار، ساخت، انتشار و میزبانی).

## کنشگران

| کنشگر | نقش |
|-------|-----|
| **خوانندگان و به‌کارگیرندگان** | از راهنما از طریق [GitHub Pages](https://mhaghighian.github.io/MLSecOps/) یا Markdown در `chapters-en/` استفاده می‌کنند و نمونه‌های `schemas/`، `policies/` و `scripts/` را بومی‌سازی می‌کنند. |
| **مشارکت‌کنندگان** | تغییرات را از طریق fork + pull request پیشنهاد می‌دهند ([CONTRIBUTING.md](CONTRIBUTING.md)، [DCO.md](DCO.md)). |
| **مالک / نگه‌دارندهٔ مخزن** | سیاست ادغام، انتشارها، تماس امنیتی، مدیریت GitHub ([GOVERNANCE.md](GOVERNANCE.md)). |
| **GitHub Actions** | راستی‌آزمایی خودکار طرحواره/Conftest/اسکنر/MkDocs، ممیزی وابستگی‌ها، استقرار Pages، امضای انتشار و ساخت‌های DOCX/PDF ([`.github/workflows/`](../../.github/workflows/)). |
| **Zenodo** (اختیاری) | ثبت DOI هنگام انتشار GitHub Release. |

## کنش‌ها (مسیر عادی)

```text
Contributor  --PR-->  DCO check + docs-check (JSON Schema, Conftest v0.71.1,
                      unittest, ai_security_scan.py, verify_repo --with-mkdocs)
                         |
                         v
                   Maintainer review -> merge to main
                         |
          +--------------+--------------+
          v                             v
   docs-check (strict CI)        Pages build + deploy
          |                             |
          v                             v
   status on PR/main              public documentation site
```

**مسیر انتشار:** نگه‌دارنده یک نسخه را برچسب‌گذاری (tag) می‌کند ← `create-release` فایل `SHA256SUMS` را تولید و با Cosign امضا می‌کند ([RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md)) ← `handbook-artifacts` فایل‌های DOCX/PDF (`HANDBOOK-SHA256SUMS.txt`) را می‌سازد و به پیش‌نویس انتشار پیوست می‌کند ← نگه‌دارنده مطابق [RELEASING.md](RELEASING.md) منتشر می‌کند.

## پایش وابستگی‌ها

وابستگی‌های ساخت کتابچه (`requirements-pages.txt`، `scripts/requirements-docx.txt`) توسط **`pip-audit`** (`.github/workflows/dependency-audit.yml`) در PRهای مرتبط و به‌صورت زمان‌بندی هفتگی اسکن می‌شوند. بررسی‌های مرجع زمان اجرا (`scripts/ai_security_scan.py`) صرفاً بر کتابخانهٔ استاندارد Python 3.12 تکیه دارند (بدون هیچ بستهٔ خارجی). **PRهای خودکار Dependabot غیرفعال می‌مانند** (همان انتخاب عملیاتی #21): PRهای دستی نگه‌دارنده به‌روزرسانی Actionها و نسخه‌های تثبیت‌شده را بدون شلوغی PR انجام می‌دهند.

## مرزهای اعتماد

- محتوای عمومی، طرحواره‌ها، سیاست‌ها و گردش‌کارهای CI در این مخزن git قرار دارند.  
- رازها (مانند توکن‌های راستی‌آزمایی Search Console) از **GitHub Actions secrets** استفاده می‌کنند و هرگز در فایل‌های کامیت‌شده قرار نمی‌گیرند ([SECURITY.md](SECURITY.md)).  
- `scripts/ai_security_scan.py` صرفاً به‌عنوان یک بازرس سرآیند/آپ‌کد/JSON بدون اجرا عمل می‌کند (برش‌های `O(header)` از طریق کتابخانهٔ استاندارد `pickletools`، `zipfile`، `json`، `struct`) تا اسکن وزن‌های نامطمئن مدل یا پیکربندی‌های MCP هرگز `pickle.loads` را فراخوانی نکند یا دستورهای سرور MCP را اجرا ننماید.  
- نمونه‌های مرجع **سیاست به‌عنوان کد (Policy-as-Code)** (`policies/` + `policies/k8s/`) و طرحواره‌های بستهٔ شواهد (`schemas/`) دروازه‌بانی پذیرش/انتشار را نشان می‌دهند و یک سرویس اعمال سیاست میزبانی‌شده نیستند.
