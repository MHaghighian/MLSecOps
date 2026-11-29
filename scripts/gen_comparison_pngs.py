#!/usr/bin/env python3
"""Render localized EN/FA/ZH technical comparison PNGs into assets/diagrams/."""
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
        "title_suffix": "— Technical Comparison",
        "subtitle": "Side-by-side engineering capabilities of MLSecOps Reference Model & Practical Guide v2.0.0 vs. external AI security standards",
        "pill_primary": "Primary Baseline: ISO/IEC 27090:2026",
        "pill_scope": "Purely Technical Scope · English",
        "col_cap": "Technical Capability",
        "col_ours_top": "MLSecOps Reference Model & Practical Guide v2.0.0",
        "col_ours_sub": "(This Project)",
        "cols": [
            ("ISO/IEC 27090:2026", ""),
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
                "Core AI Threat Taxonomy",
                "Poisoning, evasion, MIA, inversion, extraction",
                ("exec", "Covered + Gated", "Ch. 3–5, 12 → CP 4, 7"),
                ("deep", "Normative", "Cl. 6.2–6.11, Cl. 7"),
                ("prose", "Checklist", "C1, C2, C11"),
                ("prose", "Partial", "MLSVS charter; LLMSVS V2–3"),
                ("deep", "Encyclopedia", "AI Exch. + LLM01–10"),
                ("prose", "Matrix", "9-stage threats"),
                ("prose", "Prose", "L1–L2 layers"),
                ("prose", "Themes", "High-level"),
                ("deep", "TTP DB", "Canonical AML.T*"),
                ("prose", "Risk Scope", "Map/Measure"),
            ),
            (
                "CI/CD Conformance Schema",
                "Draft 2020-12 JSON + CP8↔CP9 digest bind",
                ("exec", "Executable", "Evidence Pack + Rego L1–3"),
                ("none", "None", "Prose only"),
                ("none", "None", "IDs only"),
                ("none", "None", "No schema"),
                ("none", "None", "Prose only"),
                ("none", "None", "Stage concepts"),
                ("prose", "Spec Only", "R1–R9 abstract"),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", "Clauses only"),
            ),
            (
                "Supply-Chain Provenance",
                "in-toto v1, DSSE, Witness, Archivista, AI-BOM",
                ("exec", "Executable", "Schemas + CLI + Witness Rego"),
                ("prose", "Prose", "Cl. 6.11.4, Anx B"),
                ("prose", "Checklist", "C6 items"),
                ("prose", "Partial", "LLMSVS V2, V7"),
                ("prose", "Concept", "LLM03"),
                ("deep", "Toolchain", "SLSA / Sigstore / Rekor"),
                ("prose", "Concept", "L1 / L6"),
                ("prose", "Pillar", "High-level"),
                ("prose", "TTPs", "AML.T0010/18"),
                ("prose", "Policy", "GV-SC / 8.4"),
            ),
            (
                "Built-in Model Binary Scanner",
                "Pickle VM, ZIP LFH/CRC, GGUF KV, ONNX, ST, NPY",
                ("exec", "Built-in (0-dep)", "ai_security_scan.py (1.44ms)"),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
                ("none", "None", ""),
            ),
            (
                "MCP & Coding-Agent Controls",
                "MCP09 pin, shadow npx, Unicode, $ref SSRF, Elicit",
                ("exec", "Executable", "Rego + MCP-* + App.C"),
                ("prose", "General", "Cl. 6.9–6.10"),
                ("deep", "Granular", "C10 + App.C L1–3"),
                ("prose", "LLMSVS", "V6 (MLSVS: None)"),
                ("prose", "Taxonomy", "MCP01–10 / ASI"),
                ("none", "None", ""),
                ("prose", "L7 + AARM", "Threat/auth"),
                ("none", "Minimal", ""),
                ("prose", "TTPs", "T0053, T0110"),
                ("none", "None", ""),
            ),
            (
                "Agentic Runtime Authorization",
                "Intent Gate, PDP timeout C9.5.8, skills, mTLS",
                ("exec", "Executable", "Rego + AARM R1–9 bridge"),
                ("prose", "Prose", "Cl. 6.11.4"),
                ("prose", "Checklist", "C9, C10.3.5"),
                ("prose", "LLMSVS", "V6 checklist"),
                ("prose", "Prose", "ASI02/03/06–08"),
                ("none", "None", ""),
                ("deep", "Runtime Spec", "Dedicated R1–R9"),
                ("prose", "Concept", "HITL"),
                ("prose", "Paths", "Agent TTPs"),
                ("prose", "Oversight", "Governance"),
            ),
            (
                "RAG & Multi-Tenant KV Cache",
                "Backup purge, immutable ACL, KV reuse isolation",
                ("exec", "Executable", "Schema + Rego + Ch. 4/7"),
                ("prose", "Prose", "Cl. 6.2–6.6"),
                ("prose", "Checklist", "C7, C8"),
                ("prose", "Checklist", "LLMSVS V4, V5"),
                ("prose", "Risk Item", "LLM08 RAG"),
                ("prose", "Notes", "Vector DB"),
                ("prose", "Prose", "L2 Data"),
                ("prose", "Concept", ""),
                ("prose", "TTP", "AML.T0070"),
                ("prose", "Clauses", "Annex B.7"),
            ),
            (
                "Distributed Training & FedML",
                "E.1.8 DDP/RLHF/DPO, NCCL, reward hack C3.5.2",
                ("exec", "Executable", "Rego + E.1.8 + Ch. 5 FedML"),
                ("deep", "FedML Prose", "Annex C"),
                ("prose", "Checklist", "C3.5.2, C11"),
                ("prose", "Charter", "MLSVS only"),
                ("none", "Minimal", ""),
                ("prose", "Concept", "No DDP Rego"),
                ("prose", "Prose", "L4 Infra"),
                ("prose", "Concept", ""),
                ("prose", "TTPs", "Poisoning"),
                ("prose", "Governance", ""),
            ),
            (
                "K8s vLLM & Local Runner Gates",
                "Pod/Service hardening + E.1.7 DMR isolation",
                ("exec", "Executable", "k8s Rego + localRunner"),
                ("prose", "Prose", "Annex A"),
                ("prose", "Checklist", "C4 infra"),
                ("prose", "Checklist", "LLMSVS V1"),
                ("prose", "Concept", "LLM04/10"),
                ("prose", "Concept", "No K8s Rego"),
                ("prose", "Prose", "L4 Infra"),
                ("prose", "Patterns", "Cloud serving"),
                ("prose", "TTP", "AML.T0040"),
                ("prose", "Governance", ""),
            ),
            (
                "Privacy-Safe SOC & Benchmark",
                "No raw prompt log, E.5 IR, 18-case test suite",
                ("exec", "Executable", "Rego + E.5 + 12/12, 0/6 FPR"),
                ("prose", "Prose", "Annex A"),
                ("prose", "Checklist", "C12 logging"),
                ("prose", "Checklist", "LLMSVS V3, V8"),
                ("prose", "Guidance", ""),
                ("prose", "Concept", ""),
                ("prose", "Prose", "L5 + R9"),
                ("prose", "Pillar", ""),
                ("prose", "Detections", ""),
                ("deep", "CSF Profile", "IR 8596 Detect"),
            ),
        ],
        "panel1_title": "What MLSecOps Reference Model & Practical Guide v2.0.0 Delivers Technically",
        "panel1_items": [
            ("Executable Enforcement:", "Runnable Draft 2020-12 JSON Schemas, fail-closed OPA/Conftest Rego (CP 4/7/8 ↔ CP 9 + K8s vLLM), Witness/Archivista patterns, and a zero-dependency binary/MCP scanner (18 cases: 12/12 recall, 0/6 FPR, 7/7 policy accuracy)."),
            ("vs. OWASP MLSVS:", "OWASP/www-project-mlsecops-verification-standard (2023 incubator) has only a charter page with no published controls or schemas; MLSecOps v2.0.0 provides full machine-verifiable ML/LLM/Agentic/Pretraining gates."),
        ],
        "panel2_title": "Where External Frameworks Add Complementary Technical Depth",
        "panel2_items": [
            ("OWASP AISVS & LLMSVS:", "280+ granular L1–L3 manual app/coding test items (AISVS C1–C12 + App. C) & online continual-learning checklist themes (LLMSVS V3)."),
            ("ISO 27090 / ATLAS / OpenSSF / AARM:", "Normative tradeoffs (ISO Cl. 7), canonical adversary TTP DB (AML.T*), live SLSA/Sigstore/Rekor signing infra, & runtime receipt spec (AARM R1–R9)."),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · Authors: Moslem Haghighian & Arian Gharedaghi",
        "footer_right": "Technical comparison · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
    },
    {
        "filename": "standards-comparison-fa.png",
        "lang": "fa",
        "dir": "rtl",
        "font": '"Vazirmatn", "Segoe UI", Tahoma, sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600;700&display=swap",
        "title_main": "مدل مرجع و راهنمای عملی MLSecOps",
        "title_ver": "v2.0.0",
        "title_suffix": "— مقایسه فنی استانداردها",
        "subtitle": "مقایسه کنار‌به‌کنار قابلیت‌های مهندسی در مدل مرجع و راهنمای عملی MLSecOps v2.0.0 در برابر استانداردهای امنیت هوش مصنوعی",
        "pill_primary": "مبنای اصلی: ISO/IEC 27090:2026",
        "pill_scope": "مقایسه صرفاً فنی · فارسی",
        "col_cap": "قابلیت فنی",
        "col_ours_top": "مدل مرجع و راهنمای عملی MLSecOps v2.0.0",
        "col_ours_sub": "(این پروژه)",
        "cols": [
            ("ISO/IEC 27090:2026", ""),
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
                "رده‌بندی تهدیدهای هسته ML",
                "مسموم‌سازی، گریز، MIA، وارونه‌سازی، استخراج",
                ("exec", "پوشش + گیت", "فصل ۳–۵، ۱۲ → CP 4, 7"),
                ("deep", "مرجع هنجاری", "Cl. 6.2–6.11، Cl. 7"),
                ("prose", "چک‌لیست", "C1، C2، C11"),
                ("prose", "ناقص", "منشور MLSVS؛ LLMSVS V2–3"),
                ("deep", "دانشنامه", "AI Exch. + LLM01–10"),
                ("prose", "ماتریس", "تهدیدهای ۹ مرحله‌ای"),
                ("prose", "متنی", "لایه‌های L1–L2"),
                ("prose", "محورها", "سطح بالا"),
                ("deep", "بانک TTP", "مرجع AML.T*"),
                ("prose", "دامنه ریسک", "Map / Measure"),
            ),
            (
                "طرح‌واره انطباق CI/CD",
                "JSON Draft 2020-12 + پیوند CP8↔CP9",
                ("exec", "قابل‌اجرا", "Evidence Pack + Rego"),
                ("none", "ندارد", "فقط متن"),
                ("none", "ندارد", "فقط شناسه"),
                ("none", "ندارد", "بدون طرح‌واره"),
                ("none", "ندارد", "فقط متن"),
                ("none", "ندارد", "مفهوم مراحل"),
                ("prose", "فقط مشخصات", "انتزاعی R1–R9"),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", "فقط بندها"),
            ),
            (
                "اصالت زنجیره تأمین",
                "in-toto v1، DSSE، Witness، Archivista، AI-BOM",
                ("exec", "قابل‌اجرا", "Schema + CLI + Witness"),
                ("prose", "متنی", "Cl. 6.11.4، Anx B"),
                ("prose", "چک‌لیست", "موارد C6"),
                ("prose", "ناقص", "LLMSVS V2, V7"),
                ("prose", "مفهومی", "LLM03"),
                ("deep", "زنجیره ابزار", "SLSA / Sigstore / Rekor"),
                ("prose", "مفهومی", "L1 / L6"),
                ("prose", "ستون", "سطح بالا"),
                ("prose", "TTPها", "AML.T0010/18"),
                ("prose", "سیاست", "GV-SC / 8.4"),
            ),
            (
                "اسکنر توکار باینری مدل",
                "Pickle VM، ZIP LFH/CRC، GGUF KV، ONNX، ST، NPY",
                ("exec", "توکار (۰-وابستگی)", "ai_security_scan.py (1.44ms)"),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
                ("none", "ندارد", ""),
            ),
            (
                "کنترل‌های MCP و عامل کدنویسی",
                "تثبیت MCP09، npx سایه، یونیکد، $ref SSRF، Elicit",
                ("exec", "قابل‌اجرا", "Rego + MCP-* + App.C"),
                ("prose", "عمومی", "Cl. 6.9–6.10"),
                ("deep", "دقیق", "C10 + App.C L1–3"),
                ("prose", "LLMSVS", "V6 (MLSVS: ندارد)"),
                ("prose", "رده‌بندی", "MCP01–10 / ASI"),
                ("none", "ندارد", ""),
                ("prose", "L7 + AARM", "تهدید/مجوز"),
                ("none", "کمینه", ""),
                ("prose", "TTPها", "T0053، T0110"),
                ("none", "ندارد", ""),
            ),
            (
                "سیاست زمان اجرای عامل",
                "Intent Gate، وقفه PDP C9.5.8، مهارت‌ها، mTLS",
                ("exec", "قابل‌اجرا", "Rego + پل AARM R1–9"),
                ("prose", "متنی", "Cl. 6.11.4"),
                ("prose", "چک‌لیست", "C9، C10.3.5"),
                ("prose", "LLMSVS", "چک‌لیست V6"),
                ("prose", "متنی", "ASI02/03/06–08"),
                ("none", "ندارد", ""),
                ("deep", "مشخصات اجرا", "اختصاصی R1–R9"),
                ("prose", "مفهومی", "HITL"),
                ("prose", "مسیرها", "TTPهای عامل"),
                ("prose", "نظارت", "حاکمیت"),
            ),
            (
                "RAG و ایزوله‌سازی KV Cache",
                "ابطال پشتیبان، ACL تغییرناپذیر، تفکیک KV",
                ("exec", "قابل‌اجرا", "Schema + Rego + فصل ۴/۷"),
                ("prose", "متنی", "Cl. 6.2–6.6"),
                ("prose", "چک‌لیست", "C7، C8"),
                ("prose", "چک‌لیست", "LLMSVS V4, V5"),
                ("prose", "مورد ریسک", "LLM08 RAG"),
                ("prose", "یادداشت", "پایگاه برداری"),
                ("prose", "متنی", "داده L2"),
                ("prose", "مفهومی", ""),
                ("prose", "TTP", "AML.T0070"),
                ("prose", "بندها", "Annex B.7"),
            ),
            (
                "آموزش توزیع‌شده و فدرال",
                "E.1.8 DDP/RLHF/DPO، NCCL، هک پاداش C3.5.2",
                ("exec", "قابل‌اجرا", "Rego + E.1.8 + فدرال"),
                ("deep", "متن فدرال", "Annex C"),
                ("prose", "چک‌لیست", "C3.5.2، C11"),
                ("prose", "منشور", "فقط MLSVS"),
                ("none", "کمینه", ""),
                ("prose", "مفهومی", "بدون DDP Rego"),
                ("prose", "متنی", "زیرساخت L4"),
                ("prose", "مفهومی", ""),
                ("prose", "TTPها", "مسموم‌سازی"),
                ("prose", "حاکمیت", ""),
            ),
            (
                "گیت‌های K8s vLLM و اجراگر محلی",
                "مقاوم‌سازی Pod/Service + ایزوله‌سازی DMR E.1.7",
                ("exec", "قابل‌اجرا", "k8s Rego + localRunner"),
                ("prose", "متنی", "Annex A"),
                ("prose", "چک‌لیست", "زیرساخت C4"),
                ("prose", "چک‌لیست", "LLMSVS V1"),
                ("prose", "مفهومی", "LLM04/10"),
                ("prose", "مفهومی", "بدون K8s Rego"),
                ("prose", "متنی", "زیرساخت L4"),
                ("prose", "الگوها", "سرویس ابر"),
                ("prose", "TTP", "AML.T0040"),
                ("prose", "حاکمیت", ""),
            ),
            (
                "SOC حافظ حریم خصوصی و بنچمارک",
                "عدم ثبت پرامپت خام، E.5، آزمون ۱۸ موردی",
                ("exec", "قابل‌اجرا", "Rego + E.5 + 12/12، 0/6"),
                ("prose", "متنی", "Annex A"),
                ("prose", "چک‌لیست", "لاگینگ C12"),
                ("prose", "چک‌لیست", "LLMSVS V3, V8"),
                ("prose", "راهنما", ""),
                ("prose", "مفهومی", ""),
                ("prose", "متنی", "L5 + R9"),
                ("prose", "ستون", ""),
                ("prose", "کشف", ""),
                ("deep", "پروفایل CSF", "IR 8596 Detect"),
            ),
        ],
        "panel1_title": "دستاوردهای فنی مدل مرجع و راهنمای عملی MLSecOps v2.0.0 (مفقود در استانداردهای بیرونی)",
        "panel1_items": [
            ("اجرای ماشینی کامل:", "ارائه طرح‌واره‌های Draft 2020-12، قواعد Fail-Closed در OPA/Conftest (اتصال CP 4/7/8 ↔ CP 9 + K8s vLLM)، الگوهای Witness/Archivista و اسکنر باینری/MCP بدون وابستگی (۱۸ مورد: 12/12 recall، 0/6 FPR، دقت سیاست 7/7)."),
            ("در مقایسه با OWASP MLSVS:", "مخزن OWASP/www-project-mlsecops-verification-standard (اینکیوبیتور ۲۰۲۳) فقط یک منشور پروژه بدون کنترل یا طرح‌واره منتشرشده است؛ MLSecOps v2.0.0 گیت‌های کامل از ML کلاسیک تا Pretraining را ارائه می‌دهد."),
        ],
        "panel2_title": "عمق فنی تکمیلی در استانداردهای بیرونی",
        "panel2_items": [
            ("OWASP AISVS و LLMSVS:", "بیش از ۲۸۰ مورد آزمون دستی ریزدانه L1–L3 در C1–C12 + Appendix C (در AISVS) و ملاحظات یادگیری پیوسته/برخط (LLMSVS V3)."),
            ("ISO 27090 / ATLAS / OpenSSF / AARM:", "تحلیل بده‌بستان‌های فنی (ISO Cl. 7)، بانک متعارف TTPها (AML.T*)، زیرساخت ابزار امضای SLSA/Sigstore/Rekor و مشخصات رسمی رسید کنش زمان اجرا (AARM R1–R9)."),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · نویسندگان: مسلم حقیقیان و آرین قره‌داغی",
        "footer_right": "مقایسه فنی · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
    },
    {
        "filename": "standards-comparison-zh.png",
        "lang": "zh",
        "dir": "ltr",
        "font": '"Microsoft YaHei", "PingFang SC", "Noto Sans SC", "Segoe UI", sans-serif',
        "google_font": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;600;700&display=swap",
        "title_main": "MLSecOps 参考模型与实践指南",
        "title_ver": "v2.0.0",
        "title_suffix": "— 技术能力对比",
        "subtitle": "MLSecOps 参考模型与实践指南 v2.0.0 与外部 AI 安全标准的工程技术能力并列对比",
        "pill_primary": "首要基线：ISO/IEC 27090:2026",
        "pill_scope": "纯技术范围 · 简体中文",
        "col_cap": "技术能力",
        "col_ours_top": "MLSecOps 参考模型与实践指南 v2.0.0",
        "col_ours_sub": "（本项目）",
        "cols": [
            ("ISO/IEC 27090:2026", ""),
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
                "核心 AI 威胁分类",
                "投毒、逃逸、成员推理、反演、提取",
                ("exec", "已覆盖+门禁", "第3–5、12章 → CP 4,7"),
                ("deep", "规范条款", "Cl. 6.2–6.11, Cl. 7"),
                ("prose", "清单", "C1, C2, C11"),
                ("prose", "部分", "MLSVS 章程; LLMSVS V2–3"),
                ("deep", "百科全书", "AI Exch. + LLM01–10"),
                ("prose", "矩阵", "9阶段威胁"),
                ("prose", "文本", "L1–L2 层"),
                ("prose", "支柱", "高层概述"),
                ("deep", "TTP 库", "权威 AML.T*"),
                ("prose", "风险域", "Map / Measure"),
            ),
            (
                "CI/CD 合规 Schema",
                "Draft 2020-12 JSON + CP8↔CP9 摘要绑定",
                ("exec", "可执行", "Evidence Pack + Rego"),
                ("none", "无", "仅文本"),
                ("none", "无", "仅条目 ID"),
                ("none", "无", "无 Schema"),
                ("none", "无", "仅文本"),
                ("none", "无", "仅概念阶段"),
                ("prose", "仅规范", "R1–R9 抽象规范"),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", "仅条款"),
            ),
            (
                "供应链溯源",
                "in-toto v1、DSSE、Witness、Archivista、AI-BOM",
                ("exec", "可执行", "Schema + CLI + Witness"),
                ("prose", "文本", "Cl. 6.11.4, Anx B"),
                ("prose", "清单", "C6 条目"),
                ("prose", "部分", "LLMSVS V2, V7"),
                ("prose", "概念", "LLM03"),
                ("deep", "工具链", "SLSA / Sigstore / Rekor"),
                ("prose", "概念", "L1 / L6"),
                ("prose", "支柱", "高层概述"),
                ("prose", "TTP", "AML.T0010/18"),
                ("prose", "策略", "GV-SC / 8.4"),
            ),
            (
                "内置模型二进制扫描器",
                "Pickle VM、ZIP LFH/CRC、GGUF KV、ONNX、ST、NPY",
                ("exec", "内置(零依赖)", "ai_security_scan.py (1.44ms)"),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
                ("none", "无", ""),
            ),
            (
                "MCP 与代码智能体检查",
                "MCP09 固定、影子 npx、Unicode、$ref SSRF、Elicit",
                ("exec", "可执行", "Rego + MCP-* + App.C"),
                ("prose", "通用", "Cl. 6.9–6.10"),
                ("deep", "精细化", "C10 + App.C L1–3"),
                ("prose", "LLMSVS", "V6 (MLSVS: 无)"),
                ("prose", "分类法", "MCP01–10 / ASI"),
                ("none", "无", ""),
                ("prose", "L7 + AARM", "威胁/授权"),
                ("none", "极少", ""),
                ("prose", "TTP", "T0053, T0110"),
                ("none", "无", ""),
            ),
            (
                "智能体运行时策略",
                "Intent Gate、PDP 超时 C9.5.8、固定技能、mTLS",
                ("exec", "可执行", "Rego + AARM R1–9 桥接"),
                ("prose", "文本", "Cl. 6.11.4"),
                ("prose", "清单", "C9, C10.3.5"),
                ("prose", "LLMSVS", "V6 清单"),
                ("prose", "文本", "ASI02/03/06–08"),
                ("none", "无", ""),
                ("deep", "运行时规范", "专用 R1–R9"),
                ("prose", "概念", "HITL"),
                ("prose", "路径", "智能体 TTP"),
                ("prose", "监督", "治理要求"),
            ),
            (
                "RAG 与多租户 KV Cache",
                "备份吊销、不可变 ACL、KV 复用隔离",
                ("exec", "可执行", "Schema + Rego + 第4/7章"),
                ("prose", "文本", "Cl. 6.2–6.6"),
                ("prose", "清单", "C7, C8"),
                ("prose", "清单", "LLMSVS V4, V5"),
                ("prose", "风险项", "LLM08 RAG"),
                ("prose", "说明", "向量库"),
                ("prose", "文本", "L2 数据"),
                ("prose", "概念", ""),
                ("prose", "TTP", "AML.T0070"),
                ("prose", "条款", "Annex B.7"),
            ),
            (
                "分布式预训练与联邦学习",
                "E.1.8 DDP/RLHF/DPO、NCCL、奖励黑客 C3.5.2",
                ("exec", "可执行", "Rego + E.1.8 + 第5章联邦"),
                ("deep", "联邦文本", "Annex C"),
                ("prose", "清单", "C3.5.2, C11"),
                ("prose", "章程", "仅 MLSVS"),
                ("none", "极少", ""),
                ("prose", "概念", "无 DDP Rego"),
                ("prose", "文本", "L4 基础设施"),
                ("prose", "概念", ""),
                ("prose", "TTP", "投毒攻击"),
                ("prose", "治理", ""),
            ),
            (
                "K8s vLLM 与本地运行器门禁",
                "Pod/Service 加固 + E.1.7 DMR 隔离",
                ("exec", "可执行", "k8s Rego + localRunner"),
                ("prose", "文本", "Annex A"),
                ("prose", "清单", "C4 基础设施"),
                ("prose", "清单", "LLMSVS V1"),
                ("prose", "概念", "LLM04/10"),
                ("prose", "概念", "无 K8s Rego"),
                ("prose", "文本", "L4 基础设施"),
                ("prose", "模式", "云端推理"),
                ("prose", "TTP", "AML.T0040"),
                ("prose", "治理", ""),
            ),
            (
                "隐私安全 SOC 与基准测试",
                "禁止原始提示词日志、E.5、18 用例套件",
                ("exec", "可执行", "Rego + E.5 + 12/12, 0/6"),
                ("prose", "文本", "Annex A"),
                ("prose", "清单", "C12 日志"),
                ("prose", "清单", "LLMSVS V3, V8"),
                ("prose", "指导", ""),
                ("prose", "概念", ""),
                ("prose", "文本", "L5 + R9"),
                ("prose", "支柱", ""),
                ("prose", "检测", ""),
                ("deep", "CSF 配置", "IR 8596 检测"),
            ),
        ],
        "panel1_title": "MLSecOps 参考模型与实践指南 v2.0.0 独有的核心工程技术能力",
        "panel1_items": [
            ("可执行强制校验：", "提供可运行的 Draft 2020-12 JSON Schema、Fail-Closed OPA/Conftest Rego 规则（CP 4/7/8 ↔ CP 9 + K8s vLLM）、Witness/Archivista 模式及零依赖二进制/MCP 扫描器（18 个夹具：12/12 召回率、0/6 误报率、7/7 策略准确率）。"),
            ("对比 OWASP MLSVS：", "OWASP/www-project-mlsecops-verification-standard（2023 年孵化项目）目前仅有项目章程概览而无已发布的控制清单或 Schema；本项目提供覆盖经典 ML 至分布式预训练的完整可机读验证门禁。"),
        ],
        "panel2_title": "外部标准提供互补技术深度的领域",
        "panel2_items": [
            ("OWASP AISVS 与 LLMSVS：", "涵盖 AISVS C1–C12 + Appendix C 的 280 余项 L1–L3 精细化人工测试验证条目，以及 LLMSVS V3 持续在线学习漂移检查清单。"),
            ("ISO 27090 / ATLAS / OpenSSF / AARM：", "规范化权衡分析（ISO Cl. 7）、权威对抗 TTP 库（AML.T*）、SLSA/Sigstore/Rekor 实况签名工具链及运行时凭据规范（AARM R1–R9）。"),
        ],
        "footer_left": "github.com/MHaghighian/MLSecOps · mhaghighian.github.io/MLSecOps · 作者：Moslem Haghighian & Arian Gharedaghi",
        "footer_right": "技术对比 · OpenSSF Best Practices Passing & Baseline-2 · DOI: 10.5281/zenodo.21206780",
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
            note_cls = "note muted" if cls == "none" else "note"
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
    font-size: 29px;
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
    font-size: 13px;
    font-weight: 600;
    padding: 7px 14px;
    border-radius: 999px;
    white-space: nowrap;
  }}
  .pill.secondary {{
    background: rgba(16, 185, 129, 0.12);
    border-color: rgba(16, 185, 129, 0.42);
    color: #6ee7b7;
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
    color: #7dd3fc;
    border-left: 2px solid #38bdf8;
    border-right: 2px solid #38bdf8;
  }}
  tbody tr {{ border-bottom: 1px solid rgba(148, 163, 184, 0.13); }}
  tbody tr:last-child {{ border-bottom: none; }}
  tbody tr:nth-child(even) {{ background: rgba(255, 255, 255, 0.016); }}
  td {{
    padding: 9px 10px;
    vertical-align: top;
    font-size: 11.6px;
    line-height: 1.42;
    color: #cbd5e1;
    text-align: {"right" if spec['dir'] == 'rtl' else "left"};
  }}
  td.ours {{
    background: rgba(14, 165, 233, 0.09);
    border-left: 2px solid rgba(56, 189, 248, 0.45);
    border-right: 2px solid rgba(56, 189, 248, 0.45);
    color: #e2f3ff;
  }}
  .cap {{ font-weight: 700; color: #f8fafc; font-size: 12px; }}
  .cap-sub {{ display: block; font-weight: 400; color: #94a3b8; font-size: 10.7px; margin-top: 2px; }}
  .tag {{
    display: inline-block;
    font-size: 10.5px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 4px;
    margin-bottom: 2px;
  }}
  .exec {{ background: rgba(16, 185, 129, 0.18); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.40); }}
  .deep {{ background: rgba(56, 189, 248, 0.16); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.35); }}
  .prose {{ background: rgba(245, 158, 11, 0.14); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.30); }}
  .none {{ background: rgba(148, 163, 184, 0.10); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.22); }}
  .note {{ display: block; font-size: 10.8px; color: #cbd5e1; }}
  .note.muted {{ color: #94a3b8; }}
  .delta-box {{ display: grid; grid-template-columns: 1.32fr 1fr; gap: 14px; margin-top: 4px; }}
  .panel {{
    background: rgba(12, 22, 39, 0.90);
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 12px;
    padding: 13px 16px;
  }}
  .panel h3 {{ font-size: 13px; font-weight: 700; color: #f8fafc; margin-bottom: 7px; }}
  .panel ul {{ list-style: none; }}
  .panel li {{
    font-size: 11.8px;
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
