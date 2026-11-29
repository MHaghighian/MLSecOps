# یکپارچگی انتشار (Release integrity)

انتشارهای رسمی، **تگ‌های گیت** روی [MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) هستند که به عنوان [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases) منتشر می‌شوند. آرتیفکت‌های انتشار شامل درخت منبع تگ‌شده (+ `SHA256SUMS` و امضای رمزنگاری‌شده) و برای انتشارهای جدید `v*.*.*` از طریق `.github/workflows/handbook-artifacts.yml`، فایل‌های DOCX/PDF ساخته‌شده در CI همراه با `HANDBOOK-SHA256SUMS.txt` هستند.

## آنچه منتشر می‌کنیم

برای هر انتشار رسمی (از گردش‌کار Create Release / [RELEASING.md](RELEASING.md)):

| دارایی | هدف |
|-------|---------|
| تگ گیت (مانند `v2.0.0`) | اشاره‌گر تغییرناپذیر به کامیت انتشار |
| `SHA256SUMS` | هش‌های رمزنگاری‌شده مسیرهای مرتبط با انتشار (`chapters-en/`، `assets/`، `schemas/`، `policies/`، `references/`، `releases/`، `scripts/`، `tests/`، `.github/`، مستندات ریشه) |
| `SHA256SUMS.sigstore.json` یا `.asc` | بسته بدون کلید cosign یا امضای جداگانه GPG نگهدارنده روی `SHA256SUMS` |

## راستی‌آزمایی یک انتشار

1. صفحه [GitHub Release](https://github.com/MHaghighian/MLSecOps/releases) مربوط به تگ را باز کرده و حساب منتشرکننده را تأیید کنید.  
2. فایل `SHA256SUMS` و فایل امضا را از همان انتشار دانلود کنید (در صورت پیوست بودن).  
3. تگ را checkout کرده و هش‌ها را راستی‌آزمایی کنید:

```bash
git fetch --tags
git checkout v2.0.0
python scripts/generate_release_manifest.py --verify SHA256SUMS
```

4. امضا را راستی‌آزمایی کنید (بسته بدون کلید cosign از گردش‌کار Create Release):

```bash
cosign verify-blob --bundle SHA256SUMS.sigstore.json SHA256SUMS
```

یا با GPG، اگر یک امضای جداگانه `.asc` منتشر شده باشد:

```bash
gpg --verify SHA256SUMS.asc SHA256SUMS
```

اگر یک انتشار تاریخی هنوز `SHA256SUMS` ندارد، به **تگ با توضیح** (annotated tag) و SHA کامیت نمایش‌داده‌شده در صفحه Release اعتماد کنید؛ انتشارهای جدید از این فرآیند پیروی می‌کنند.
