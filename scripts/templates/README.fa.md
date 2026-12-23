# قالب مرجع DOCX

ابزار Pandoc از `reference.docx` فقط برای **استایل‌های Word** (تیترها، متن اصلی، جدول‌ها و زیرنویس‌ها) استفاده می‌کند.

## رفتار پیش‌فرض

`scripts/build-docx.py` به این ترتیب به‌دنبال فایل قالب می‌گردد:

1. آرگومان CLI با نام `--reference`
2. متغیر محیطی `MLSECOPS_REFERENCE_DOCX`
3. `scripts/templates/reference.docx` (همین پوشه)
4. فایل‌های قدیمی فضای کاری (`MLSecOps-Guide-v0.1.pre-v0.1.2-backup.docx` و غیره)
5. **دانلود خودکار** از [نسخه DOCX انتشار v1.0.0 در GitHub](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) در نخستین اجرا

## استفاده از قالب خودتان

فایل Word دلخواه خود را با نام `reference.docx` در همین پوشه قرار دهید یا آن را با فلگ `--reference path/to/file.docx` معرفی کنید.

برای ساخت یک قالب حداقلی که فقط استایل‌ها را از یک خروجی موجود راهنما داشته باشد:

```bash
pandoc -o reference.docx --print-default-data-file reference.docx
# then paste styles from your guide into that file in Word, or use a prior release DOCX as-is
```

فایل `reference.docx` در gitignore قرار دارد (فایل باینری حجیم). نسخه استاندارد استایل‌دهی‌شده خود را در فضای کاری نگه دارید یا از بخش Releases دانلود کنید.
