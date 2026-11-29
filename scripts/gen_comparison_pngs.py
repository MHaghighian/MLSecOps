#!/usr/bin/env python3
"""Render balanced, collaborative EN/FA/ZH technical comparison PNGs into assets/diagrams/."""
from __future__ import annotations

from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "diagrams"

SPECS = [
    {
        "filename": "standards-comparison-en.png",
        "lang": "en",
        "dir": "ltr",
        "font": '"Segoe UI", "Inter", system-ui, -apple-system, sans-serif',
        "title_main": "MLSecOps Reference Model & Practical Guide",
        "title_ver": "v2.0.0",
        "title_suffix": "— Complementary Technical Landscape",
        "subtitle": "How MLSecOps Reference Model & Practical Guide v2.0.0 operationalizes upstream standards into executable CI/CD controls",
        "pill_primary": "Built on: ISO/IEC 27090:2026 + OWASP + ATLAS + NIST",
        "pill_scope": "Shared Foundations & Executable Glue · EN",
        "col_cap": "Technical Layer / Capability",
        "col_ours_top": "MLSecOps Reference Model & Practical Guide v2.0.0",
        "col_ours_sub": "(Executable Companion)",
        "cols": [
            ("ISO/IEC 27090:2026", "Primary Baseline"),
            ("OWASP AISVS", "v1.01 / 1.02-dev"),
            ("OWASP MLSVS", "& LLMSVS"),
            ("OWASP Top 10", "& AI Exchange"),
            ("OpenSSF", "Secure MLOps"),
            ("CSA MAESTRO", "& AARM"),
            ("Google", "SAIF"),
            ("MITRE", "ATLAS"),
            ("NIST AI RMF", "& ISO 42001"),
        ],
        "rows": [
            (
                "Normative AI Compromises & Tradeoffs",
                "Poisoning, evasion, MIA, inversion, Cl. 7 tradeoffs",
                ("exec", "Aligned + Gated", "Maps Cl. 5–7 & Anx A–C to CP 4/7"),
                ("lead", "Leads (Normative)", "Canonical Clauses 6–7 & Anx C"),
                ("shared", "Aligned", "C1, C2, C11 checks"),
                ("shared", "Partial", "MLSVS charter; LLMSVS V2"),
                ("lead", "Co-Author", "AI Exchange feeds ISO 27090"),
                ("shared", "Aligned", "9-stage lifecycle"),
                ("shared", "Aligned", "L1–L2 layers"),
                ("shared", "Aligned", "Platform pillars"),
                ("shared", "Shared", "Adversarial basis"),
                ("shared", "Shared", "Risk context"),
            ),
            (
                "Granular Verification Catalog Breadth",
                "Hundreds of L1–L3 testable requirement items",
                ("shared", "Core Subset", "Maps key IDs to schemas & Rego"),
                ("shared", "Principles", "High-level controls"),
                ("lead", "Leads (280+)", "C1–C12 + App. C L1–L3"),
                ("shared", "LLMSVS V1–8", "MLSVS: 2023 charter only"),
                ("shared", "Checklists", "LLM01–10 / MCP01–10"),
                ("shared", "Control Map", "Stage controls"),
                ("shared", "Threat Grid", "L1–L7 / R1–R9"),
                ("shared", "Pillars", "6 principles"),
                ("shared", "Mitigations", "Tactic mappings"),
                ("lead", "Governance", "42001 Annexes"),
            ),
            (
                "Adversary TTPs & Incident Intelligence",
                "Empirical techniques, sub-techniques & case studies",
                ("shared", "Mapped + IR", "Ch. 3, 10, 13 & E.5 playbooks"),
                ("shared", "Taxonomy", "Compromise types"),
                ("shared", "Threat Links", "Control mapping"),
                ("shared", "Threats", "LLM focus"),
                ("lead", "Leads (Lists)", "LLM / Agentic / MCP Top 10"),
                ("shared", "Threats", "Pipeline matrix"),
                ("lead", "Agentic L1–7", "Multi-agent model"),
                ("shared", "Platform", "Cloud threat model"),
                ("lead", "Leads (CTI)", "Canonical AML.T* + incidents"),
                ("shared", "Risk Scope", "Map function"),
            ),
            (
                "Supply-Chain Tooling & Signing Infra",
                "SLSA / Sigstore ecosystem vs. in-toto/Witness schemas",
                ("exec", "Schemas + Rego", "in-toto v1 / DSSE / Witness / AI-BOM"),
                ("shared", "Guidance", "Cl. 6.11.4, Anx B"),
                ("shared", "C6 Controls", "L1–L3 checklist"),
                ("shared", "V2, V7", "LLM supply chain"),
                ("shared", "LLM03", "Supply chain risk"),
                ("lead", "Leads (Tooling)", "SLSA / Sigstore / Rekor infra"),
                ("shared", "L1 / L6", "Model & gov"),
                ("shared", "Supply Chain", "Enterprise controls"),
                ("shared", "AML.T0010/18", "Supply TTPs"),
                ("shared", "GV-SC / 8.4", "Supplier policy"),
            ),
            (
                "Agentic Threat Modeling & Runtime Spec",
                "Intent Gate, PDP timeouts, delegation, AARM R1–R9",
                ("exec", "Rego + Bridge", "pdpTimeoutFailClosed + AARM map"),
                ("shared", "Cl. 6.11.4", "Least privilege"),
                ("lead", "Leads (C9)", "Granular agent controls"),
                ("shared", "LLMSVS V6", "Agent/plugin checks"),
                ("shared", "ASI / MCP", "Top 10 initiatives"),
                ("muted", "Scope: MLOps", "Classical focus"),
                ("lead", "Leads (Spec)", "MAESTRO + AARM R1–R9 spec"),
                ("shared", "HITL Themes", "Cloud patterns"),
                ("shared", "T0053/T0110", "Agent TTPs"),
                ("shared", "Oversight", "Human-in-loop"),
            ),
            (
                "RAG, KV Cache Isolation & Pretraining",
                "Backup purge, KV reuse, E.1.8 DDP/RLHF, Annex C FedML",
                ("exec", "Schemas + Rego", "E.1.8, KV reuse, backup purge, Ch. 5"),
                ("lead", "FedML Prose", "Annex C decentralized ML"),
                ("shared", "C3.5.2 / C7–8", "Reward hack & RAG ACL"),
                ("shared", "V3–V5", "Includes V3 online learning"),
                ("shared", "LLM08", "RAG & embeddings"),
                ("shared", "Train Stage", "General training"),
                ("shared", "L2 / L4", "Data & compute"),
                ("shared", "Infra", "Training infra"),
                ("shared", "AML.T0070", "RAG & poison"),
                ("shared", "Annex B.7", "Data lineage"),
            ),
            (
                "Executable CI/CD Contracts (CP8↔CP9)",
                "Draft 2020-12 Evidence Pack + Fail-Closed Rego Gates",
                ("exec", "Executable Layer", "JSON Schemas + Rego + K8s vLLM"),
                ("muted", "Tool-Agnostic", "Normative prose standard"),
                ("muted", "Tool-Agnostic", "Verification specification"),
                ("muted", "Tool-Agnostic", "Checklist / charter"),
                ("muted", "Tool-Agnostic", "Knowledge / rankings"),
                ("muted", "Architecture", "Whitepaper / concepts"),
                ("muted", "Architecture", "Spec / threat model"),
                ("muted", "Framework", "Executive / cloud"),
                ("muted", "Knowledge DB", "Adversary matrix"),
                ("muted", "Governance", "Management / CSF"),
            ),
            (
                "Built-in Static Binary & MCP Scanner",
                "Pickle VM, GGUF >64KB, ONNX, MCP09, $ref, Elicit + 18-case suite",
                ("exec", "Built-in Sample", "ai_security_scan.py (12/12, 0/6 FPR)"),
                ("muted", "Vendor-Neutral", "Defers to tools"),
                ("muted", "Vendor-Neutral", "Defers to tools"),
                ("muted", "Ecosystem Links", "Lists external tools"),
                ("muted", "Ecosystem Links", "Lists external tools"),
                ("muted", "Integrations", "Points to Sigstore"),
                ("muted", "Spec-Only", "No bundled scanner"),
                ("muted", "Guidance", "Recommends scanners"),
                ("muted", "CTI Only", "Detection guidance"),
                ("muted", "Process Only", "IR 8596 CSF profiles"),
            ),
        ],
        "panel1_title": "How MLSecOps v2.0.0 Complements External Standards (Shared & Executable Glue)",
        "panel1_items": [
            ("Stands on Upstream Standards:", "Does not compete with ISO/IEC 27090, OWASP AISVS/Top 10, OpenSSF, CSA MAESTRO/AARM, MITRE ATLAS, NIST, or SAIF — maps their guidance directly into CI/CD contracts."),
            ("Operational Glue Layer:", "Bridges the intentional gap where vendor-agnostic standards stop at prose/checklists by providing runnable Draft 2020-12 JSON Schemas, OPA/Conftest Rego (CP 4/7/8 ↔ CP 9 + K8s), Witness/Archivista patterns, and a sample scanner complementing ModelScan/Garak."),
        ],
        "panel2_title": "Where Upstream Frameworks Remain Authoritative & Deeper",
        "panel2_items": [
            ("Standards & Checklists:", "ISO/IEC 27090:2026 leads in normative threat/tradeoff rigor (Cl. 6–7, Anx C); OWASP AISVS (280+ items) & LLMSVS (V1–V8 incl. online learning V3) lead in verification granularity (MLSVS has only a 2023 charter)."),
            ("Threat CTI, Tooling & Runtime Specs:", "MITRE ATLAS leads in adversary TTPs (AML.T*), OpenSSF in SLSA/Sigstore/Rekor infra, CSA MAESTRO/AARM in formal multi-agent runtime specs (R1–R9), and NIST IR 8596 / ISO 42001 in organizational governance."),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · Authors: Moslem Haghighian & Arian Gharedaghi",
        "footer_right": "Complementary technical view · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
    },
    {
        "filename": "standards-comparison-fa.png",
        "lang": "fa",
        "dir": "rtl",
        "font": '"Vazirmatn", "Segoe UI", Tahoma, sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;700&display=swap",
        "title_main": "مدل مرجع و راهنمای عملی MLSecOps",
        "title_ver": "v2.0.0",
        "title_suffix": "— نقشه هم‌افزایی و مقایسه فنی",
        "subtitle": "چگونگی تبدیل استانداردهای بالادستی به کنترل‌های اجرایی CI/CD و نقاط اشتراک و مکمل میان مدل مرجع MLSecOps و استانداردهای بین‌المللی",
        "pill_primary": "متکی بر: ISO/IEC 27090:2026 + OWASP + ATLAS + NIST",
        "pill_scope": "اشتراکات و لایه اجرایی مکمل · فارسی",
        "col_cap": "لایه فنی / قابلیت",
        "col_ours_top": "مدل مرجع و راهنمای عملی MLSecOps v2.0.0",
        "col_ours_sub": "(لایه مکمل اجرایی)",
        "cols": [
            ("ISO/IEC 27090:2026", "مبنای اصلی"),
            ("OWASP AISVS", "v1.01 / 1.02-dev"),
            ("OWASP MLSVS", "و LLMSVS"),
            ("OWASP Top 10", "و AI Exchange"),
            ("OpenSSF", "Secure MLOps"),
            ("CSA MAESTRO", "و AARM"),
            ("Google", "SAIF"),
            ("MITRE", "ATLAS"),
            ("NIST AI RMF", "و ISO 42001"),
        ],
        "rows": [
            (
                "تعریف هنجاری رخدادها و بده‌بستان‌ها",
                "مسموم‌سازی، گریز، MIA، وارونه‌سازی، بده‌بستان Cl. 7",
                ("exec", "هم‌راستا + گیت", "نگاشت Cl. 5–7 و Anx A–C به CP 4/7"),
                ("lead", "مرجع اصلی", "بندهای ۶–۷ و پیوست C"),
                ("shared", "هم‌راستا", "موارد C1, C2, C11"),
                ("shared", "بخشی", "منشور MLSVS؛ V2 در LLMSVS"),
                ("lead", "مشارکت‌کننده", "AI Exchange در ISO 27090"),
                ("shared", "هم‌راستا", "چرخه ۹ مرحله‌ای"),
                ("shared", "هم‌راستا", "لایه‌های L1–L2"),
                ("shared", "هم‌راستا", "ستون‌های پلتفرم"),
                ("shared", "مشترک", "بستر خصمانه"),
                ("shared", "مشترک", "زمینه ریسک"),
            ),
            (
                "گستردگی چک‌لیست‌های آزمون جزئی",
                "صدها مورد نیازمندی قابل آزمون در سطوح L1–L3",
                ("shared", "زیرمجموعه هسته", "اجرایی‌سازی IDهای کلیدی در Schema/Rego"),
                ("shared", "اصول کلی", "کنترل‌های سطح بالا"),
                ("lead", "پیشتاز (+۲۸۰)", "C1–C12 + App. C در L1–L3"),
                ("shared", "LLMSVS V1–8", "MLSVS: فقط منشور ۲۰۲۳"),
                ("shared", "چک‌لیست", "LLM01–10 / MCP01–10"),
                ("shared", "نقشه کنترل", "کنترل‌های مرحله‌ای"),
                ("shared", "شبکه تهدید", "L1–L7 / R1–R9"),
                ("shared", "ستون‌ها", "۶ اصل اجرایی"),
                ("shared", "کاهش ریسک", "نگاشت تاکتیک"),
                ("lead", "حاکمیت", "پیوست‌های ۴۲۰۰۱"),
            ),
            (
                "ماتریس TTP مهاجم و رخدادهای واقعی",
                "تکنیک‌ها، زیرتکنیک‌ها و مطالعات موردی تجربی",
                ("shared", "نگاشت + IR", "فصل ۳، ۱۰، ۱۳ و E.5"),
                ("shared", "رده‌بندی", "انواع رخداد"),
                ("shared", "پیوند تهدید", "نگاشت کنترل"),
                ("shared", "تهدیدها", "تمرکز LLM"),
                ("lead", "مرجع فهرست", "Top 10 در LLM/Agentic/MCP"),
                ("shared", "تهدیدها", "ماتریس پایپ‌لاین"),
                ("lead", "عامل L1–L7", "مدل چندعاملی"),
                ("shared", "پلتفرم", "مدل تهدید ابر"),
                ("lead", "مرجع CTI", "بانک AML.T* و رخدادها"),
                ("shared", "دامنه ریسک", "کارکرد Map"),
            ),
            (
                "زنجیره ابزار و زیرساخت امضا",
                "اکوسیستم SLSA / Sigstore در برابر طرح‌واره in-toto",
                ("exec", "Schema + Rego", "in-toto v1 / DSSE / Witness / AI-BOM"),
                ("shared", "راهنما", "Cl. 6.11.4، Anx B"),
                ("shared", "کنترل C6", "چک‌لیست L1–L3"),
                ("shared", "V2, V7", "زنجیره تأمین LLM"),
                ("shared", "LLM03", "ریسک زنجیره"),
                ("lead", "پیشتاز (ابزار)", "زیرساخت SLSA / Sigstore / Rekor"),
                ("shared", "L1 / L6", "مدل و حاکمیت"),
                ("shared", "زنجیره تأمین", "کنترل سازمانی"),
                ("shared", "AML.T0010/18", "TTPهای تأمین"),
                ("shared", "GV-SC / 8.4", "سیاست تأمین‌کننده"),
            ),
            (
                "مدل‌سازی تهدید عاملی و مجوز زمان اجرا",
                "Intent Gate، وقفه PDP، تفویض اختیار، AARM R1–R9",
                ("exec", "Rego + پل", "pdpTimeoutFailClosed + پل AARM"),
                ("shared", "Cl. 6.11.4", "کمترین دسترسی"),
                ("lead", "پیشتاز (C9)", "کنترل‌های دقیق عامل"),
                ("shared", "LLMSVS V6", "بررسی عامل/افزونه"),
                ("shared", "ASI / MCP", "ابتکارات Top 10"),
                ("muted", "دامنه: MLOps", "تمرکز کلاسیک"),
                ("lead", "مرجع (Spec)", "معماری MAESTRO + AARM R1–R9"),
                ("shared", "محور HITL", "الگوهای ابر"),
                ("shared", "T0053/T0110", "TTPهای عامل"),
                ("shared", "نظارت", "نظارت انسانی"),
            ),
            (
                "RAG، ایزوله‌سازی KV Cache و پیش‌آموزش",
                "ابطال پشتیبان، KV، E.1.8 DDP/RLHF و فدرال",
                ("exec", "Schema + Rego", "E.1.8، KV، ابطال پشتیبان، فصل ۵"),
                ("lead", "متن فدرال", "پیوست C یادگیری غیرمتمرکز"),
                ("shared", "C3.5.2 / C7–8", "هک پاداش و ACL"),
                ("shared", "V3–V5", "شامل یادگیری برخط V3"),
                ("shared", "LLM08", "RAG و جاسازی"),
                ("shared", "فاز آموزش", "آموزش عمومی"),
                ("shared", "L2 / L4", "داده و پردازش"),
                ("shared", "زیرساخت", "زیرساخت آموزش"),
                ("shared", "AML.T0070", "RAG و مسموم‌سازی"),
                ("shared", "Annex B.7", "تبارشناسی داده"),
            ),
            (
                "قراردادهای اجرایی CI/CD (CP8↔CP9)",
                "Evidence Pack JSON + گیت‌های Fail-Closed Rego",
                ("exec", "لایه اجرایی", "JSON Schema + Rego + K8s vLLM"),
                ("muted", "مستقل از ابزار", "استاندارد متنی هنجاری"),
                ("muted", "مستقل از ابزار", "مشخصات راستی‌آزمایی"),
                ("muted", "مستقل از ابزار", "چک‌لیست / منشور"),
                ("muted", "مستقل از ابزار", "دانشنامه / رتبه‌بندی"),
                ("muted", "معماری مفهومی", "وایت‌پیپر / مفاهیم"),
                ("muted", "معماری مفهومی", "مشخصات / مدل تهدید"),
                ("muted", "چارچوب", "راهنمای ابری"),
                ("muted", "پایگاه دانش", "ماتریس مهاجم"),
                ("muted", "حاکمیت", "مدیریت / CSF"),
            ),
            (
                "اسکنر ایستای توکار مدل و MCP",
                "Pickle VM، GGUF >64KB، ONNX، MCP09، $ref و بنچمارک",
                ("exec", "نمونه توکار", "ai_security_scan.py (12/12, 0/6 FPR)"),
                ("muted", "بی‌طرف ابزاری", "واگذار به ابزارها"),
                ("muted", "بی‌طرف ابزاری", "واگذار به ابزارها"),
                ("muted", "ارجاع اکوسیستم", "معرفی ابزارها"),
                ("muted", "ارجاع اکوسیستم", "معرفی ابزارها"),
                ("muted", "یکپارچه‌سازی", "ارجاع به Sigstore"),
                ("muted", "فقط مشخصات", "بدون اسکنر"),
                ("muted", "راهنما", "توصیه اسکنر"),
                ("muted", "فقط CTI", "راهنمای کشف"),
                ("muted", "فقط فرآیند", "پروفایل IR 8596"),
            ),
        ],
        "panel1_title": "جایگاه MLSecOps v2.0.0 در کنار استانداردها (اشتراک و چسب اجرایی)",
        "panel1_items": [
            ("متکی بر استانداردهای بالادستی:", "رقیب یا جایگزین ISO/IEC 27090، OWASP AISVS/Top 10، OpenSSF، CSA MAESTRO/AARM، MITRE ATLAS، NIST یا SAIF نیست — بلکه راهنمایی‌های آن‌ها را مستقیم به قراردادهای CI/CD نگاشت می‌کند."),
            ("لایه اجرایی مکمل:", "دقیقاً در نقطه‌ای که استانداردهای بی‌طرف متوقف می‌شوند، طرح‌واره‌های Draft 2020-12، قواعد OPA/Conftest Rego (CP 4/7/8 ↔ CP 9 + K8s)، الگوهای Witness/Archivista و اسکنر نمونه مکمل ModelScan/Garak را ارائه می‌دهد."),
        ],
        "panel2_title": "حوزه‌هایی که استانداردهای بالادستی مرجع و عمیق‌تر هستند",
        "panel2_items": [
            ("استانداردها و کاتالوگ‌های آزمون:", "ISO/IEC 27090:2026 در تحلیل هنجاری تهدید/بده‌بستان (Cl. 6–7, Anx C) و OWASP AISVS (+۲۸۰ مورد) و LLMSVS (از جمله یادگیری برخط V3) در عمق چک‌لیست پیشرو هستند (MLSVS فقط منشور ۲۰۲۳ دارد)."),
            ("تهدیدشناسی، زنجیره ابزار و زمان اجرا:", "MITRE ATLAS در بانک تکنیک‌ها (AML.T*)، OpenSSF در ابزارهای SLSA/Sigstore/Rekor، CSA در مشخصات زمان اجرای R1–R9 و NIST IR 8596 / ISO 42001 در حاکمیت سازمانی مرجع اصلی‌اند."),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · نویسندگان: مسلم حقیقیان و آرین قره‌داغی",
        "footer_right": "نمای فنی مکمل و هم‌افزا · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
    },
    {
        "filename": "standards-comparison-zh.png",
        "lang": "zh",
        "dir": "ltr",
        "font": '"Microsoft YaHei", "PingFang SC", "Noto Sans SC", "Segoe UI", sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;600;700&display=swap",
        "title_main": "MLSecOps 参考模型与实践指南",
        "title_ver": "v2.0.0",
        "title_suffix": "— 互补性技术全景对比",
        "subtitle": "MLSecOps 参考模型与实践指南 v2.0.0 如何立足上游国际标准，并将其落地为可执行的 CI/CD 安全契约",
        "pill_primary": "基于：ISO/IEC 27090:2026 + OWASP + ATLAS + NIST",
        "pill_scope": "共同基础与可执行粘合层 · 简体中文",
        "col_cap": "技术层级 / 能力",
        "col_ours_top": "MLSecOps 参考模型与实践指南 v2.0.0",
        "col_ours_sub": "（可执行配套层）",
        "cols": [
            ("ISO/IEC 27090:2026", "首要基线"),
            ("OWASP AISVS", "v1.01 / 1.02-dev"),
            ("OWASP MLSVS", "与 LLMSVS"),
            ("OWASP Top 10", "与 AI Exchange"),
            ("OpenSSF", "Secure MLOps"),
            ("CSA MAESTRO", "与 AARM"),
            ("Google", "SAIF"),
            ("MITRE", "ATLAS"),
            ("NIST AI RMF", "与 ISO 42001"),
        ],
        "rows": [
            (
                "规范性 AI 受损与权衡定义",
                "投毒、逃逸、MIA、反演、Clause 7 权衡",
                ("exec", "对齐 + 门禁", "映射 Cl. 5–7 与 Anx A–C 至 CP 4/7"),
                ("lead", "权威规范", "规范 Clauses 6–7 与 Annex C"),
                ("shared", "已对齐", "C1, C2, C11 检查"),
                ("shared", "部分涵盖", "MLSVS 章程; LLMSVS V2"),
                ("lead", "联合贡献", "AI Exchange 贡献 ISO 27090"),
                ("shared", "已对齐", "9 阶段生命周期"),
                ("shared", "已对齐", "L1–L2 层"),
                ("shared", "已对齐", "平台支柱"),
                ("shared", "共同基础", "对抗攻击基线"),
                ("shared", "共同基础", "风险上下文"),
            ),
            (
                "精细化 L1–L3 验证清单广度",
                "数百项可逐条测试的应用与智能体要求",
                ("shared", "核心子集", "将关键 ID 落地至 Schema/Rego"),
                ("shared", "高层原则", "通用控制原则"),
                ("lead", "领先 (280+)", "C1–C12 + App. C L1–L3"),
                ("shared", "LLMSVS V1–8", "MLSVS：仅 2023 年章程"),
                ("shared", "检查清单", "LLM01–10 / MCP01–10"),
                ("shared", "控制映射", "阶段控制点"),
                ("shared", "威胁网格", "L1–L7 / R1–R9"),
                ("shared", "支柱框架", "6 大原则"),
                ("shared", "缓解措施", "战术映射"),
                ("lead", "管理治理", "42001 附录"),
            ),
            (
                "对抗者 TTP 矩阵与事件情报",
                "实战攻击技术、子技术及真实事件案例",
                ("shared", "映射 + 剧本", "第 3、10、13 章及 E.5"),
                ("shared", "威胁分类", "受损类型"),
                ("shared", "威胁关联", "控制映射"),
                ("shared", "威胁主题", "聚焦 LLM"),
                ("lead", "权威清单", "LLM / Agentic / MCP Top 10"),
                ("shared", "威胁映射", "流水线矩阵"),
                ("lead", "智能体 L1–7", "多层威胁模型"),
                ("shared", "平台威胁", "云端威胁模型"),
                ("lead", "领先 (CTI)", "权威 AML.T* 与事件库"),
                ("shared", "风险范围", "Map 功能"),
            ),
            (
                "供应链工具链与签名基础设施",
                "SLSA / Sigstore 生态与 in-toto/Witness Schema",
                ("exec", "Schema + Rego", "in-toto v1 / DSSE / Witness / AI-BOM"),
                ("shared", "原则指导", "Cl. 6.11.4, Anx B"),
                ("shared", "C6 控制", "L1–L3 清单"),
                ("shared", "V2, V7", "LLM 供应链"),
                ("shared", "LLM03", "供应链风险"),
                ("lead", "领先 (工具链)", "SLSA / Sigstore / Rekor 生态"),
                ("shared", "L1 / L6", "模型与治理"),
                ("shared", "供应链", "企业控制"),
                ("shared", "AML.T0010/18", "供应链 TTP"),
                ("shared", "GV-SC / 8.4", "供应商策略"),
            ),
            (
                "智能体威胁建模与运行时规范",
                "Intent Gate、PDP 超时、委托跳数、AARM R1–R9",
                ("exec", "Rego + 桥接", "pdpTimeoutFailClosed + AARM 映射"),
                ("shared", "Cl. 6.11.4", "最小权限原则"),
                ("lead", "领先 (C9)", "精细智能体控制"),
                ("shared", "LLMSVS V6", "智能体与插件"),
                ("shared", "ASI / MCP", "Top 10 专项"),
                ("muted", "重心: MLOps", "偏经典阶段"),
                ("lead", "领先 (规范)", "MAESTRO + AARM R1–R9 规范"),
                ("shared", "HITL 主题", "云端模式"),
                ("shared", "T0053/T0110", "智能体 TTP"),
                ("shared", "人工监督", "治理监督"),
            ),
            (
                "RAG、KV 缓存隔离与预训练/联邦",
                "备份吊销、KV 隔离、E.1.8 DDP/RLHF、Annex C",
                ("exec", "Schema + Rego", "E.1.8、KV 复用、备份吊销、第 5 章"),
                ("lead", "联邦规范", "Annex C 去中心化 ML"),
                ("shared", "C3.5.2 / C7–8", "奖励黑客与 ACL"),
                ("shared", "V3–V5", "含 V3 在线学习"),
                ("shared", "LLM08", "RAG 与嵌入"),
                ("shared", "训练阶段", "通用训练威胁"),
                ("shared", "L2 / L4", "数据与算力"),
                ("shared", "基础设施", "训练底座"),
                ("shared", "AML.T0070", "RAG 投毒"),
                ("shared", "Annex B.7", "数据血缘"),
            ),
            (
                "可执行 CI/CD 契约 (CP8↔CP9)",
                "Draft 2020-12 Evidence Pack + Fail-Closed Rego",
                ("exec", "可执行层", "JSON Schema + Rego + K8s vLLM"),
                ("muted", "工具中立", "规范性文字标准"),
                ("muted", "工具中立", "验证规范标准"),
                ("muted", "工具中立", "清单 / 章程"),
                ("muted", "工具中立", "百科 / 风险排序"),
                ("muted", "参考架构", "白皮书 / 概念"),
                ("muted", "架构规范", "规范 / 威胁建模"),
                ("muted", "管理框架", "高管 / 云端框架"),
                ("muted", "知识库", "对抗战术矩阵"),
                ("muted", "治理框架", "管理体系 / CSF"),
            ),
            (
                "内置模型二进制与 MCP 静态扫描",
                "Pickle VM、GGUF >64KB、ONNX、MCP09、$ref 与基准",
                ("exec", "内置示例扫描", "ai_security_scan.py (12/12, 0/6 FPR)"),
                ("muted", "厂商中立", "交由外部工具"),
                ("muted", "厂商中立", "交由外部工具"),
                ("muted", "生态索引", "列举社区工具"),
                ("muted", "生态索引", "列举社区工具"),
                ("muted", "生态集成", "指向 Sigstore"),
                ("muted", "仅规范", "不含扫描代码"),
                ("muted", "原则指导", "建议配合扫描器"),
                ("muted", "仅 CTI", "检测建议"),
                ("muted", "仅流程", "IR 8596 CSF"),
            ),
        ],
        "panel1_title": "MLSecOps v2.0.0 在标准体系中的定位（共同基础与可执行粘合层）",
        "panel1_items": [
            ("立足上游国际标准：", "不与 ISO/IEC 27090、OWASP AISVS/Top 10、OpenSSF、CSA MAESTRO/AARM、MITRE ATLAS、NIST 或 SAIF 竞争——而是将其安全要求工程化映射为可执行的 CI/CD 契约。"),
            ("填补可执行落地层：", "在上游中立标准有意止步于条文与清单之处，提供可运行的 Draft 2020-12 JSON Schema、OPA/Conftest Rego 门禁（CP 4/7/8 ↔ CP 9 + K8s）、Witness/Archivista 模式及补充 ModelScan/Garak 的示例扫描器。"),
        ],
        "panel2_title": "外部标准与框架保持权威领先的领域",
        "panel2_items": [
            ("标准与检查清单广度：", "ISO/IEC 27090:2026 在威胁与权衡规范（Cl. 6–7, Anx C）上领先；OWASP AISVS（280+ 条目）与 LLMSVS（V1–V8 含在线学习 V3）在测试颗粒度上领先（MLSVS 目前仅有 2023 年章程）。"),
            ("情报、工具链与运行时规范：", "MITRE ATLAS 在对抗者 TTP 库（AML.T*）、OpenSSF 在 SLSA/Sigstore/Rekor 基础设施、CSA MAESTRO/AARM 在智能体运行时规范（R1–R9）、NIST IR 8596 / ISO 42001 在组织治理上保持权威领先。"),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · 作者：Moslem Haghighian & Arian Gharedaghi",
        "footer_right": "互补型技术全景对比 · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
    },
]


def build_html(spec: dict) -> str:
    col_headers = "\n".join(
        f'<th>{escape(c0)}{f"<br><span style=\'font-weight:400;font-size:10.5px;color:#94a3b8\'>{escape(c1)}</span>" if c1 else ""}</th>'
        for c0, c1 in spec["cols"]
    )
    body_rows = []
    for row in spec["rows"]:
        cap, sub, ours, *others = row
        cells = [
            f'<td><span class="cap">{escape(cap)}</span><span class="cap-sub">{escape(sub)}</span></td>',
            f'<td class="ours"><span class="tag {ours[0]}">{escape(ours[1])}</span><span class="note">{escape(ours[2])}</span></td>',
        ]
        for cls, badge, note in others:
            note_cls = "note muted" if cls == "muted" else "note"
            note_html = f'<span class="{note_cls}">{escape(note)}</span>' if note else ""
            cells.append(f'<td><span class="tag {cls}">{escape(badge)}</span>{note_html}</td>')
        body_rows.append("<tr>\n" + "\n".join(cells) + "\n</tr>")

    p1_items = "\n".join(f"<li><strong>{escape(k)}</strong> {escape(v)}</li>" for k, v in spec["panel1_items"])
    p2_items = "\n".join(f"<li><strong>{escape(k)}</strong> {escape(v)}</li>" for k, v in spec["panel2_items"])
    font_link = f'<link rel="stylesheet" href="{spec["google_font"]}" />' if spec.get("google_font") else ""

    return f"""<!doctype html>
<html lang="{spec['lang']}" dir="{spec['dir']}">
<head>
<meta charset="utf-8" />
{font_link}
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1860px;
    background: radial-gradient(circle at 10% 0%, #102a4c 0%, #091324 55%, #060d19 100%);
    font-family: {spec['font']};
    color: #e6edf7;
    padding: 32px 38px 26px 38px;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 18px;
    gap: 20px;
  }}
  .title {{
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: #f8fafc;
    margin-bottom: 5px;
  }}
  .title span {{ color: #38bdf8; }}
  .subtitle {{ font-size: 14px; color: #94a3b8; }}
  .badges {{ display: flex; gap: 10px; align-items: center; flex-shrink: 0; margin-top: 4px; }}
  .pill {{
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
    font-size: 12.5px;
    font-weight: 600;
    padding: 7px 14px;
    border-radius: 999px;
    white-space: nowrap;
  }}
  .pill.secondary {{
    background: rgba(148, 163, 184, 0.12);
    border-color: rgba(148, 163, 184, 0.35);
    color: #cbd5e1;
  }}
  .card {{
    background: rgba(12, 22, 39, 0.90);
    border: 1px solid rgba(56, 189, 248, 0.24);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 18px 46px rgba(0, 0, 0, 0.45);
    margin-bottom: 14px;
  }}
  table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
  thead th {{
    background: linear-gradient(180deg, #132847 0%, #0f2039 100%);
    color: #f1f5f9;
    font-size: 12px;
    font-weight: 700;
    text-align: {"right" if spec['dir'] == 'rtl' else "left"};
    padding: 11px 10px;
    border-bottom: 1px solid rgba(56, 189, 248, 0.28);
    line-height: 1.35;
  }}
  thead th.ours {{
    background: linear-gradient(180deg, #0b3b54 0%, #092c40 100%);
    color: #bae6fd;
    border-left: 2px solid #38bdf8;
    border-right: 2px solid #38bdf8;
  }}
  tbody tr {{ border-bottom: 1px solid rgba(148, 163, 184, 0.13); }}
  tbody tr:last-child {{ border-bottom: none; }}
  tbody tr:nth-child(even) {{ background: rgba(255, 255, 255, 0.016); }}
  td {{
    padding: 9px 10px;
    vertical-align: top;
    font-size: 11.5px;
    line-height: 1.42;
    color: #cbd5e1;
    text-align: {"right" if spec['dir'] == 'rtl' else "left"};
  }}
  td.ours {{
    background: rgba(14, 165, 233, 0.06);
    border-left: 2px solid rgba(56, 189, 248, 0.40);
    border-right: 2px solid rgba(56, 189, 248, 0.40);
    color: #e2f3ff;
  }}
  .cap {{ font-weight: 700; color: #f8fafc; font-size: 12px; }}
  .cap-sub {{ display: block; font-weight: 400; color: #94a3b8; font-size: 10.6px; margin-top: 2px; }}
  .tag {{
    display: inline-block;
    font-size: 10.4px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 4px;
    margin-bottom: 2px;
  }}
  .exec {{ background: rgba(16, 185, 129, 0.16); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.36); }}
  .lead {{ background: rgba(56, 189, 248, 0.18); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.40); }}
  .shared {{ background: rgba(139, 92, 246, 0.14); color: #c4b5fd; border: 1px solid rgba(139, 92, 246, 0.32); }}
  .muted {{ background: rgba(148, 163, 184, 0.10); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.22); }}
  .note {{ display: block; font-size: 10.7px; color: #cbd5e1; }}
  .note.muted {{ color: #94a3b8; }}
  .delta-box {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 4px; }}
  .panel {{
    background: rgba(12, 22, 39, 0.90);
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 12px;
    padding: 13px 16px;
  }}
  .panel h3 {{ font-size: 13px; font-weight: 700; color: #f8fafc; margin-bottom: 7px; }}
  .panel ul {{ list-style: none; }}
  .panel li {{
    font-size: 11.7px;
    line-height: 1.48;
    color: #cbd5e1;
    margin-bottom: 4px;
    {"padding-right: 14px;" if spec['dir'] == 'rtl' else "padding-left: 14px;"}
    position: relative;
  }}
  .panel li::before {{
    content: "•";
    position: absolute;
    {"right: 0;" if spec['dir'] == 'rtl' else "left: 0;"}
    color: #38bdf8;
    font-weight: 700;
  }}
  .panel li strong {{ color: #f8fafc; }}
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 12px;
    font-size: 12px;
    color: #94a3b8;
  }}
</style>
</head>
<body>
  <div class="header">
    <div>
      <div class="title">{escape(spec['title_main'])} <span>{escape(spec['title_ver'])}</span> {escape(spec['title_suffix'])}</div>
      <div class="subtitle">{escape(spec['subtitle'])}</div>
    </div>
    <div class="badges">
      <div class="pill">{escape(spec['pill_primary'])}</div>
      <div class="pill secondary">{escape(spec['pill_scope'])}</div>
    </div>
  </div>
  <div class="card">
    <table>
      <colgroup>
        <col style="width: 16.5%"><col style="width: 13.5%"><col style="width: 8.0%"><col style="width: 8.2%">
        <col style="width: 8.4%"><col style="width: 8.2%"><col style="width: 8.0%"><col style="width: 8.4%">
        <col style="width: 6.4%"><col style="width: 6.8%"><col style="width: 7.6%">
      </colgroup>
      <thead>
        <tr>
          <th>{escape(spec['col_cap'])}</th>
          <th class="ours">{escape(spec['col_ours_top'])}<br><span style="font-weight:500;font-size:10.5px;color:#bae6fd">{escape(spec['col_ours_sub'])}</span></th>
          {col_headers}
        </tr>
      </thead>
      <tbody>
        {"".join(body_rows)}
      </tbody>
    </table>
  </div>
  <div class="delta-box">
    <div class="panel">
      <h3>{escape(spec['panel1_title'])}</h3>
      <ul>{p1_items}</ul>
    </div>
    <div class="panel">
      <h3>{escape(spec['panel2_title'])}</h3>
      <ul>{p2_items}</ul>
    </div>
  </div>
  <div class="footer">
    <div>{escape(spec['footer_left'])}</div>
    <div>{escape(spec['footer_right'])}</div>
  </div>
</body>
</html>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = None
        for ch in ("msedge", "chrome"):
            try:
                browser = p.chromium.launch(channel=ch)
                break
            except Exception:
                continue
        if browser is None:
            browser = p.chromium.launch()
        try:
            for spec in SPECS:
                page = browser.new_page(viewport={"width": 1860, "height": 1150}, device_scale_factor=2)
                page.set_content(build_html(spec), wait_until="networkidle")
                page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
                height = page.evaluate("document.body.scrollHeight")
                page.set_viewport_size({"width": 1860, "height": height})
                out = OUT_DIR / spec["filename"]
                page.screenshot(path=str(out), full_page=True)
                page.close()
                print(f"Rendered {out}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
