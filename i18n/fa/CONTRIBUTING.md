# مشارکت در مدل مرجع و راهنمای عملی MLSecOps

سپاسگزاریم که به بهبود یک **مرجع عملی** باز برای امنیت هوش مصنوعی در سراسر چرخهٔ حیات کمک می‌کنید.

## پیش از شروع

- [README.fa.md](../../README.fa.md) و [GETTING-STARTED.fa.md](../../GETTING-STARTED.fa.md) را بخوانید  
- [CHANGELOG.md](CHANGELOG.md) را بررسی کنید — انتشار جاری **v1.5.0** است  
- اصلاحات، نگاشت‌ها، ردیابی‌پذیری، مطالعات موردی و بهبودهای پیوست E را بر افزودن فصل‌های جدید ترجیح دهید، مگر اینکه از پیش در یک Issue دربارهٔ آن بحث شده باشد  

## نحوهٔ مشارکت

### گزارش یک مشکل

1. [موارد ثبت‌شدهٔ موجود (Issues)](https://github.com/MHaghighian/MLSecOps/issues) را جستجو کنید  
2. یک Issue با مشخصات فصل، بخش و رفتار مورد انتظار در برابر رفتار واقعی باز کنید  
3. برای ایده‌ها از [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) استفاده کنید  

### ارسال Pull Request

1. مخزن را Fork کنید  
2. شاخه بسازید: `fix/chapter-6-typo` یا `docs/readme-clarity`  
3. فایل‌های Markdown را در مسیر `chapters-en/` (یا مستندات پروژه در ریشهٔ مخزن) ویرایش کنید  
4. PRها را متمرکز نگه دارید — تا حد امکان هر PR فقط یک موضوع  
5. برای ادعاهای واقعی و فنی، به فصل و منبع مرجع ارجاع دهید  
6. هر کامیت را با DCO امضا کنید (`git commit -s`) — [DCO.md](DCO.md) را ببینید  
7. پیش از باز کردن PR، بررسی‌های محلی زیر را اجرا کنید  

## گواهی مبدأ توسعه‌دهنده (Developer Certificate of Origin)

همهٔ کامیت‌ها **باید** شامل خط `Signed-off-by` باشند. جزئیات: [DCO.md](DCO.md).

## وابستگی‌ها (نحوهٔ انتخاب، دریافت و پیگیری آن‌ها)

این پروژه مستندات‌محور است. وابستگی‌های مستقیم زبانی حداقلی هستند و در داخل مخزن تعریف شده‌اند:

| فایل | هدف | نحوهٔ دریافت | نحوهٔ پیگیری |
|------|-----|--------------|--------------|
| [requirements-pages.txt](../../requirements-pages.txt) | ساخت وب‌سایت MkDocs (CI + محلی) | `pip install -r …` | نگهداری‌شده در git؛ به‌صورت دستی در PRها به‌روزرسانی می‌شود |
| [scripts/requirements-docx.txt](../../scripts/requirements-docx.txt) | خروجی اختیاری DOCX | `pip install -r …` | نگهداری‌شده در git؛ به‌صورت دستی در PRها به‌روزرسانی می‌شود |
| GitHub Actions در [`.github/workflows/`](../../.github/workflows/) | CI/CD | Action marketplace | تثبیت و به‌روزرسانی نسخهٔ اکشن‌ها در PRهای گردش‌کار |

ما بسته‌های FLOSS تثبیت‌شده یا با بازهٔ نسخه‌ای مشخص از PyPI را ترجیح می‌دهیم. وابستگی‌های جدید نیازمند یک توجیه کوتاه در PR هستند. ما درخت کد اسکنرهای امنیتی نامرتبط هوش مصنوعی را در این مخزن راهنما قرار نمی‌دهیم (vendor نمی‌کنیم).

## دستورالعمل‌های ساخت

**خوانندگان** نیازی به ساخت چیزی ندارند: از [وب‌سایت مستندات](https://mhaghighian.github.io/MLSecOps/) استفاده کنید یا `chapters-en/` را مرور نمایید.

**نگه‌دارندگان / مشارکت‌کنندگان** (ساخت وب‌سایت و راستی‌آزمایی کامل تضمین کیفیت):

پیش‌نیازها: Python 3.12+، pip، و به‌صورت اختیاری [Conftest](https://www.conftest.dev/) (`v0.71.1` در CI) برای ارزیابی OPA Rego.

```bash
python -m pip install -r requirements-pages.txt check-jsonschema jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python -m unittest discover -s tests
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json --fail-on HIGH
```

`scripts/verify_repo.py` موارد زیر را اعتبارسنجی می‌کند: فایل‌های YAML گردش‌کارها، کدگذاری UTF-8 (بدون BOM در فایل‌های `.py`/`.rego`/`.json`/`.js`)، همگام‌سازی نسخهٔ `CITATION.cff` ↔ `mkdocs.yml` ↔ `prepare_pages.py`، اعتبارسنجی سخت‌گیرانهٔ Draft 2020-12 JSON Schema و موارد منفی (از جمله بررسی تاریخ تقویمی RFC-3339)، برابری YAML/JSON/Mermaid در سراسر همهٔ فصل‌ها، پوشش فایل‌های مانیفست انتشار، آزمون‌های واحد پایتون، بررسی‌های دود (smoke checks) اسکنر، فیکسچرهای قبولی/رد شدن Conftest و ممیزی تک‌گذری پیوندها و لنگرهای خراب HTML در `site/`. برای تعریف دقیق کارهای CI به `.github/workflows/docs-check.yml` و برای جزئیات خط فرمان به [راهنمای scripts](../../scripts/README.md) مراجعه کنید.

اختیاری (خروجی Word) — همچنین به [Pandoc](https://pandoc.org/) برای `scripts/build-docx.py` نیاز دارد:

```bash
python -m pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py
```

## رهنمودهای نگارش محتوا

### سبک نگارش

- زبان انگلیسی شفاف و حرفه‌ای  
- هماهنگی با اصطلاحات موجود: **نقاط کنترل (control points)**، **تصمیم‌های انتشار (release decisions)**، **بستهٔ شواهد (Evidence Pack)**  
- استناد به چارچوب‌ها (OWASP، MITRE ATLAS، NIST) برای نگاشت‌های واقعی  
- تفکیک الگوهای نمایشی از رخدادهای مستندشده (فصل ۱۳ را ببینید)  

### قالب‌بندی

- استفادهٔ صرف از Markdown برای محتوای فصل‌ها  
- نمودارها: فایل `assets/diagrams/source/*.mmd` (و بلوک متناظر ` ```mermaid ` در فصل) را ویرایش کنید و PNG را در `assets/diagrams/` خروجی بگیرید؛ فصل‌ها هر دو حالت Mermaid + `![](../assets/diagrams/…png)` را نگه می‌دارند تا در صورت رندر نشدن Mermaid، GitHub و Word همچنان قابل اتکا باشند  
- استفاده از جدول برای نگاشت‌ها  
- دستورهای ابزارها به [پیوست فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md#پیوست-مرجع-اطلاعرسان-دستورات-ابزارها) تعلق دارند — مطالعهٔ اختیاری  
- هنگام افزودن کنترل‌های واقعی یا ادعاهای تهدید، بخش‌های اصلی را با **`### References / Source mapping`** به پایان برسانید — [قرارداد ردیابی‌پذیری فصل ۱۵](../../chapters-fa/15-conclusion-appendix.md#قرارداد-ردیابی-و-نگاشت-منابع) را ببینید  

### دقت فنی

- ابزارهای تأییدنشده یا ادعاهای CVE را بدون منبع اولیه اضافه نکنید  
- این تلقی را ایجاد نکنید که OWASP/OpenSSF/NIST این راهنما را تأیید رسمی کرده‌اند  
- الگوهای پیوست E **اطلاع‌رسان (informative)** هستند — هنگام افزودن نمونه‌ها این نکته را ذکر کنید  

## فرایند بازبینی

1. بازبینی نگه‌دارنده از نظر دقت و یکپارچگی  
2. بررسی پیوندها برای ارجاعات داخلی  
3. قبولی ساخت مستندات در CI الزامی است  
4. ادغام (Merge) پس از هم‌راستایی با دامنهٔ انتشار جاری  

## مسائل امنیتی در این مخزن

[SECURITY.md](SECURITY.md) را ببینید — برای نشت اعتبارنامه‌ها یا جزئیات بهره‌برداری Issue عمومی ثبت نکنید.

## مجوز

با مشارکت، موافقت می‌کنید که مشارکت‌های شما تحت مجوز [CC BY-SA 4.0](../../LICENSE) منتشر شوند.

## پرسشی دارید؟

یک [گفت‌وگو (Discussion)](https://github.com/MHaghighian/MLSecOps/discussions) یا Issue باز کنید.
