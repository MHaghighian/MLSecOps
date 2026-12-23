# طراحی — کنشگران و کنش‌ها

این مخزن یک **مدل مرجع، راهنمای عملیاتی و نمونه‌های مرجع قابل اجرا** (اسکیماهای JSON، سیاست‌های OPA/Conftest و ابزارهای راستی‌آزمایی ایستای فقط‌خواندنی) منتشر می‌کند، نه یک سرویس میزبانی‌شده در زمان اجرا. نمودار زیر جریان کاری خود پروژه (نگارش، راستی‌آزمایی خودکار، ساخت، انتشار و میزبانی) را نشان می‌دهد.

## کنشگران

| کنشگر | نقش |
|-------|-----|
| **خوانندگان و کاربران** | از طریق [GitHub Pages](https://mhaghighian.github.io/MLSecOps/) یا فایل‌های Markdown در `chapters-en/` از راهنما استفاده می‌کنند و نمونه‌های `schemas/`، `policies/` و `scripts/` را متناسب با محیط خود سفارشی می‌کنند. |
| **مشارکت‌کنندگان** | تغییرات را از طریق fork و pull request پیشنهاد می‌دهند ([CONTRIBUTING.md](CONTRIBUTING.md)، [DCO.md](DCO.md)). |
| **مالک / نگه‌دارنده مخزن** | مدیریت سیاست ادغام، انتشار نسخه‌ها، رسیدگی به گزارش‌های امنیتی و تنظیمات GitHub ([GOVERNANCE.md](GOVERNANCE.md)). |
| **GitHub Actions** | اجرای خودکار راستی‌آزمایی اسکیما/Conftest/اسکنر/MkDocs، ممیزی وابستگی‌ها، استقرار Pages، امضای انتشار و ساخت خروجی‌های DOCX/PDF ([`.github/workflows/`](../../.github/workflows/)). |
| **Zenodo** (اختیاری) | ثبت DOI هنگام انتشار هر نسخه در GitHub Release. |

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

**مسیر انتشار:** نگه‌دارنده یک تگ نسخه می‌زند ← گردش‌کار `create-release` فایل `SHA256SUMS` را تولید و با Cosign امضا می‌کند ([RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md)) ← گردش‌کار `handbook-artifacts` فایل‌های DOCX/PDF و `HANDBOOK-SHA256SUMS.txt` را می‌سازد و به پیش‌نویس انتشار پیوست می‌کند ← نگه‌دارنده مطابق [RELEASING.md](RELEASING.md) انتشار را نهایی می‌کند.

## پایش وابستگی‌ها

وابستگی‌های ساخت کتابچه (`requirements-pages.txt`، `scripts/requirements-docx.txt`) توسط **`pip-audit`** (`.github/workflows/dependency-audit.yml`) در PRهای مرتبط و به‌صورت هفتگی اسکن می‌شوند. بررسی‌های مرجع زمان اجرا (`scripts/ai_security_scan.py`) صرفاً به کتابخانه استاندارد Python 3.12 وابسته‌اند و هیچ بسته خارجی ندارند. **PRهای خودکار Dependabot غیرفعال هستند** (تصمیم عملیاتی #21)؛ نگه‌دارنده به‌صورت دستی Actionها و نسخه‌های قفل‌شده را بدون ایجاد PRهای اضافی به‌روزرسانی می‌کند.

## مرزهای اعتماد

- محتوای عمومی، اسکیماها، سیاست‌ها و گردش‌کارهای CI در این مخزن Git نگهداری می‌شوند.  
- رازها (مانند توکن‌های تایید Search Console) در **GitHub Actions secrets** ذخیره می‌شوند و هرگز در مخزن کامیت نمی‌شوند ([SECURITY.md](SECURITY.md)).  
- `scripts/ai_security_scan.py` صرفاً به‌عنوان یک بازرس بدون اجرای هدر/آپ‌کد/JSON عمل می‌کند (خواندن محدود با پیچیدگی `O(header)` از طریق کتابخانه استاندارد `pickletools`، `zipfile`، `json`، `struct`)؛ بنابراین هنگام اسکن وزن‌های نامطمئن مدل یا پیکربندی‌های MCP هرگز `pickle.loads` فراخوانی نمی‌شود و هیچ دستوری از سرور MCP اجرا نمی‌گردد.  
- نمونه‌های مرجع **سیاست به‌عنوان کد (Policy-as-Code)** (`policies/` + `policies/k8s/`) و اسکیماهای بسته شواهد (`schemas/`) منطق دروازه‌بانی پذیرش و انتشار را نشان می‌دهند و یک سرویس میزبانی‌شده اعمال سیاست نیستند.
