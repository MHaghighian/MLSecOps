# یکپارچگی انتشار (Release integrity)

انتشارهای رسمی، **تگ‌های Git** روی مخزن [MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) هستند که به‌عنوان [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases) منتشر می‌شوند. آرتیفکت‌های انتشار شامل درخت منبع تگ‌شده (به‌همراه `SHA256SUMS` و امضای رمزنگاری‌شده) و برای نسخه‌های جدید `v*.*.*` که از طریق `.github/workflows/handbook-artifacts.yml` ساخته می‌شوند، فایل‌های DOCX/PDF به‌همراه `HANDBOOK-SHA256SUMS.txt` هستند.

## آنچه منتشر می‌کنیم

برای هر انتشار رسمی (از طریق گردش‌کار Create Release / [RELEASING.md](RELEASING.md)):

| دارایی | هدف |
|-------|---------|
| تگ Git (مانند `v2.0.0`) | اشاره‌گر تغییرناپذیر به کامیت انتشار |
| `SHA256SUMS` | هش‌های (Digest) رمزنگاری فایل‌های مرتبط با انتشار (`chapters-en/`، `assets/`، `schemas/`، `policies/`، `references/`، `releases/`، `scripts/`، `tests/`، `.github/`، مستندات ریشه) |
| `SHA256SUMS.sigstore.json` یا `.asc` | باندل بدون کلید (Keyless) cosign یا امضای جداگانه GPG نگه‌دارنده روی `SHA256SUMS` |

## راستی‌آزمایی یک انتشار

1. صفحه [GitHub Release](https://github.com/MHaghighian/MLSecOps/releases) مربوط به تگ را باز کنید و حساب منتشرکننده را تأیید نمایید.  
2. فایل `SHA256SUMS` و فایل امضا را از همان انتشار دانلود کنید (در صورت پیوست بودن).  
3. تگ را checkout کرده و هش‌ها را راستی‌آزمایی کنید:

```bash
git fetch --tags
git checkout v2.0.0
python scripts/generate_release_manifest.py --verify SHA256SUMS
```

4. امضا را راستی‌آزمایی کنید (باندل بدون کلید cosign تولیدشده در گردش‌کار Create Release):

```bash
cosign verify-blob --bundle SHA256SUMS.sigstore.json SHA256SUMS
```

یا با GPG، اگر یک امضای جداگانه `.asc` منتشر شده باشد:

```bash
gpg --verify SHA256SUMS.asc SHA256SUMS
```

اگر یک انتشار قدیمی هنوز فایل `SHA256SUMS` ندارد، به **تگ توضیح‌دار (Annotated Tag)** و هش کامیت نمایش‌داده‌شده در صفحه Release اتکا کنید؛ انتشارهای جدید همگی از این فرآیند پیروی می‌کنند.
