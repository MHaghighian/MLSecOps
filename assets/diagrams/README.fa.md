# دارایی‌های نمودار (PNG)

خروجی‌های ایستای نمودار که در راهنما استفاده می‌شوند (GitHub، Word، PDF، MkDocs).

| فایل فصل | فایل‌های PNG | منبع Mermaid |
|---|---|---|
| `01-intro.md` | `01-intro_01.png`، `01-intro_02.png` | `source/01-intro_01.mmd`، … |
| `06-pipeline.md` | `06-pipeline_01.png`، `06-pipeline_02.png` | `source/06-pipeline_01.mmd`، … |
| `07-llm-rag-security.md` | `07-llm-rag-security_01.png` … `_03.png` | `source/07-llm-rag-security_*.mmd` |
| `08-agentic-ai-security.md` | `08-agentic-ai-security_01.png` … `_06.png` | `source/08-agentic-ai-security_*.mmd` |
| `09-anti-patterns.md` | `09-anti-patterns_01.png` | `source/09-anti-patterns_01.mmd` |
| `10-monitoring-soc-ir.md` | `10-monitoring-soc-ir_01.png`، `_02.png` | `source/10-monitoring-soc-ir_*.mmd` |
| `11-governance-evidence.md` | `11-governance-evidence_01.png`، `_02.png` | `source/11-governance-evidence_*.mmd` |
| `12-threat-control-tools-map.md` | `12-threat-control-tools-map_01.png` | `source/12-threat-control-tools-map_01.mmd` |
| `16-kubernetes-deployment-reference.md` | `16-kubernetes-deployment-reference_01.png` | `source/16-kubernetes-deployment-reference_01.mmd` |
| `17-appendix-e-implementation-reference.md` | `17-appendix-e-implementation-reference_01.png` … `_21.png`، `_e17.png` (+ `_07`–`_21.svg` دست‌ساز در موارد ذکرشده) | `source/17-appendix-e-implementation-reference_*.mmd` (+ `_07`–`_21.svg`) |

**نمودارهای مثال A (`_07`–`_12`):** SVG دست‌ساز (فایل طراحی اصلی) + PNG (جاسازی‌شده در فصل‌ها). فایل‌های `.mmd` Mermaid برای `_07`–`_09` صرفاً به‌عنوان پشتیبان نگه داشته شده‌اند؛ `_10`–`_12` به‌صورت SVG-first طراحی شده‌اند (حلقه/حافظه، زیرساخت، لایه‌ها).

**نمودارهای مثال B (`_13`–`_15`):** طراحی‌شده به‌صورت SVG-first (معماری ایمن‌نشده، معماری ایمن‌شده، جریان‌های ingest و chat).

**نمودارهای مثال C (`_16`–`_18`):** طراحی‌شده به‌صورت SVG-first (سرویس‌دهی ایمن‌نشده، پذیرش و ایزوله‌سازی ایمن‌شده، جریان‌های admit و serve).

**نمودارهای مثال D (`_19`–`_21`):** طراحی‌شده به‌صورت SVG-first (وب‌سایت ایمن‌نشده، زمان‌های اجرای تفکیک‌شده و ایمن‌شده، جریان‌های chat و enqueue).

```bash
python scripts/gen_example_a_svgs.py
python scripts/gen_example_a_flow_mitigation_svgs.py
python scripts/gen_example_b_svgs.py
python scripts/gen_example_c_svgs.py --png
python scripts/gen_example_d_svgs.py --png
# then rasterize source/*.svg → assets/diagrams/*.png (e.g. @resvg/resvg-js)
```

**بازتولید سایر PNGها:** `source/*.mmd` را ویرایش کنید، سپس از ریشه مخزن اجرا نمایید:

```bash
python scripts/build-docx.py --render-mermaid
```

**انتشار:** فصل‌ها هم شامل یک بلوک ` ```mermaid ` (برگرفته از همین منابع) و هم تصویر PNG زیر آن هستند. MkDocs Pages نمودار Mermaid را از طریق `extra_javascript` رندر می‌کند؛ GitHub و Word تصویر PNG را به‌عنوان پشتیبان نگه می‌دارند.

**چرا PNG باقی می‌ماند:** رندرر داخلی Mermaid در گیت‌هاب اغلب روی نمودارهای طولانی `flowchart LR` و نویسه‌های ویژه دچار خطا می‌شود و پس از نمایش اسپینر، پیام *Unable to render rich display* نشان می‌دهد.
