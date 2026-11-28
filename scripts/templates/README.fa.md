# قالب مرجع DOCX

پاندوک (Pandoc) از `reference.docx` فقط برای **سبک‌های Word** (عناوین، متن بدنه، جدول‌ها، زیرنویس‌ها) استفاده می‌کند.

## رفتار پیش‌فرض

`scripts/build-docx.py` به این ترتیب به‌دنبال قالب می‌گردد:

1. آرگومان CLI با نام `--reference`
2. متغیر محیطی `MLSECOPS_REFERENCE_DOCX`
3. `scripts/templates/reference.docx` (همین پوشه)
4. فایل‌های قدیمی فضای کاری (`MLSecOps-Guide-v0.1.pre-v0.1.2-backup.docx` و غیره)
5. **بارگیری خودکار** از [DOCX انتشار v1.0.0 در GitHub](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) در نخستین اجرا

## استفاده از قالب خودتان

فایل Word سبک‌دهی‌شده خود را با نام `reference.docx` در اینجا کپی کنید یا `--reference path/to/file.docx` را ارسال نمایید.

برای ایجاد یک قالب کمینه صرفاً حاوی سبک از یک خروجی موجود راهنما:

```bash
pandoc -o reference.docx --print-default-data-file reference.docx
# then paste styles from your guide into that file in Word, or use a prior release DOCX as-is
```

`reference.docx` در gitignore قرار دارد (فایل باینری حجیم). خروجی سبک‌دهی‌شده متعارف خود را در فضای کاری نگه دارید یا از بخش Releases بارگیری کنید.
