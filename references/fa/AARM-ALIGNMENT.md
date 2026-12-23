# هم‌راستایی با AARM

**AARM** ([مدیریت زمان اجرای اقدام خودگردان / Autonomous Action Runtime Management](https://aarm.dev/)) یک مشخصه فنی باز از سوی [Cloud Security Alliance](https://cloudsecurityalliance.org/research/working-groups/autonomous-action-runtime-management-aarm) برای ایمن‌سازی اقدام‌های هوش مصنوعی در زمان اجراست؛ یعنی رهگیری، مجوزدهی و ثبت لاگ ممیزی پیش از اجرای هر اقدام.

این صفحه مفاهیم AARM را با بخش‌های مختلف **مدل مرجع و راهنمای عملی MLSecOps** نگاشت می‌دهد. این سند یک **نگاشت تکمیلی** است، نه سند رسمی AARM یا ادعای انطباق با آن. برای الزامات رسمی، به [مشخصه AARM](https://aarm.dev/spec) مراجعه کنید.

---

## نگاشت

| AARM | MLSecOps |
|------|----------|
| مجوزدهی زمان اجرا (`Runtime Authorization`) | [فصل ۸ — امنیت سیستم‌های ایجنتی](../../chapters-fa/08-agentic-ai-security.md) |
| زمینه (`Context`) | [فصل ۷](../../chapters-fa/07-llm-rag-security.md) (زمینه بازیابی / پرامپت) · [فصل ۸](../../chapters-fa/08-agentic-ai-security.md) (حافظه ایجنت) · [فصل ۱۱ — بسته شواهد](../../chapters-fa/11-governance-evidence.md#بسته-شواهد-evidence-pack-چیست) (رسیدهای ممیزی) |
| قصد (`Intent`) | [`Intent Gate`](../../chapters-fa/08-agentic-ai-security.md#دروازه-قصد-intent-gate) (فصل ۸) |
| پایش زمان اجرا (`Runtime Monitoring`) | [فصل ۱۰ — پایش، SOC و پاسخ به رخداد](../../chapters-fa/10-monitoring-soc-ir.md) |
| مدل تهدید (`Threat Model`) | [فصل ۲ — دامنه و مدل تهدید](../../chapters-fa/02-scope-risk-threat-model.md) |
| پیاده‌سازی (`Implementation`) | [پیوست E — مرجع پیاده‌سازی](../../chapters-fa/17-appendix-e-implementation-reference.md) |

---

## الزامات AARM (ارجاع متقابل سریع)

| الزام AARM | بخش مرتبط در MLSecOps |
|------------------|------------------|
| R1 رهگیری پیش از اجرا | فصل ۸ — `Intent Gate`، سیاست ابزار |
| R2 انباشت زمینه | فصل ۷، فصل ۸ |
| R3 هم‌راستایی سیاست و قصد | فصل ۸ — `Intent Gate` |
| R4 تصمیم‌های مجوزدهی (اجازه / رد / اصلاح / تشدید احراز هویت / تعویق) | فصل ۸ — `HITL`، ابزارهای با دسترسی محدود |
| R5 رسیدهای مقاوم در برابر دستکاری | فصل ۱۱ — بسته شواهد (`Evidence Pack`) |
| R6 پیوند هویت | فصل ۲، فصل ۸ |
| R7 فاصله معنایی / انحراف قصد (توسعه‌یافته) | فصل ۸، فصل ۱۰ |
| R8 صدور تله‌متری (توسعه‌یافته) | فصل ۱۰ |
| R9 اعمال حداقل دسترسی (توسعه‌یافته) | فصل ۸ — ابزارهای با دسترسی محدود، `MCP` |

---

## چارچوب‌های مرتبط

- ابتکار امنیت سیستم‌های ایجنتی `OWASP` — [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)
- `OWASP AI Exchange` — [فصل ۱](../../chapters-fa/01-intro.md#رابطه-با-owasp-ai-exchange)
- `CSA MAESTRO` — [فصل ۱۵ منابع](../../chapters-fa/15-conclusion-appendix.md#مراجع)

---

*نگاشت تکمیلی · مدل مرجع و راهنمای عملی MLSecOps · گواهی انطباق با AARM نیست*
