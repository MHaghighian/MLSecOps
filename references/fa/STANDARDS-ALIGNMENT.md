# هم‌راستایی با استانداردها و پروفایل انطباق

این مرجع نگاشت‌های متقابل در سطح بند را از **مدل مرجع و راهنمای عملی MLSecOps** به استانداردهای بیرونی امنیت هوش مصنوعی در کنار یک **پروفایل انطباق MLSecOps (`MLS-*`)** رسمی و قابل‌راستی‌آزمایی ماشینی تجمیع می‌کند.

> **یادداشت مرزی:** این سند نگاشت‌های متقابل مستقل اجتماعی و یک طرح‌واره فنی انطباق را ارائه می‌دهد. این سند یک طرح گواهی‌نامه رسمی، بازتولید هنجاری استاندارد ISO (متن دارای حق نشر ISO/IEC تنها بر اساس موضوع بند ارجاع داده شده است)، یا تشخیص انطباق حقوقی **نیست**.

---

## ۱. پروفایل انطباق MLSecOps (سطوح ۱–۳ `MLS-*`)

کنترل‌ها به ازای هر انتشار در بخش `conformanceProfile` بسته شواهد (`profileVersion`، `targetLevel` `1 | 2 | 3`، `controlIds`) تعریف‌شده در [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) اعلام می‌شوند و به‌طور اختیاری درون یک پاکت متعارف **`https://in-toto.io/Statement/v1`** ([`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json)) پیچیده می‌شوند.

| شناسه کنترل | حداقل سطح | دامنه | الزام فنی | اعمال اجرایی |
|---|---|---|---|---|
| `MLS-DT-01` | L1 | داده و RAG (`CP 4`) | URI تبارشناسی دادگان، کلاس حساسیت و قبولی پویش PII پیش از آموزش/ورود ثبت شده باشد | `cp4_dataAndRagAclGate.status == "PASS"`، `dataProvenance.piiScanResult` |
| `MLS-DT-02` | L2 | داده و RAG (`CP 4`) | هش شاخص پایگاه داده برداری ردیابی شود؛ حذف/ابطال شامل رپلیکاها، پشتیبان‌های سرد و اسنپ‌شات‌ها باشد | `cp8_cp9_admission.rego` در صورت تنظیم `vectorIndexVersionHash` مقدار `backupRevocationVerified != false` را بررسی می‌کند |
| `MLS-SC-01` | L1 | زنجیره تأمین (`CP 5, 9`) | digest رمزنگاری SHA-256 وزن‌ها میان تأیید `CP 8` و پذیرش `CP 9` پیوند داده شود (`configSnapshotHash` برای `Managed-API`) | برابری `boundToCp9Digest` در `cp8_cp9_admission.rego` + `cp9_checkpointVerified` |
| `MLS-SC-02` | L2 | زنجیره تأمین (`CP 5, 6`) | مؤلفه‌های CycloneDX AI-BOM با هش‌های معتبر SHA-256 (بدون MD5/SHA-1)، صفر `aisbom:unreadable`، بازرسی ایستای آرتیفکت مدل | قواعد `components` در `cp8_cp9_admission.rego` + `ai_security_scan.py --model` (`MODEL-*`) |
| `MLS-SC-03` | L3 | زنجیره تأمین (`CP 8, 9`) | بسته شواهد انتشار پیچیده‌شده در `in-toto` v1 Statement امضاشده + DSSE (`application/vnd.in-toto+json`)، مجموعه‌های گام Witness / ذخیره‌سازی گراف Archivista و منشأ TEE | `mlsecops-attestation.v1.schema.json`، `dsse-envelope.v1.schema.json`، `--emit-dsse`، `policies/witness/mlsecops-witness-policy.json`، [INTOTO-WITNESS-ARCHIVISTA](INTOTO-WITNESS-ARCHIVISTA.md) |
| `MLS-CP-01` | L1 | دروازه‌های چرخه حیات (`CP 1–8`) | `sharedResponsibilityRecord` نام‌گذاری‌شده (`modelOwner`، `platformOwner`، `socOwner`) + دروازه‌های مسدودکننده `CP 4 / 7 / 8` | قواعد مالکیت و دروازه در `cp8_cp9_admission.rego` |
| `MLS-CP-02` | L2 | اعتبارسنجی (`CP 7`) | آستانه کمی خصمانه/تیم قرمز (`agentMisalignmentScore <= 0.15`، `redTeamPhasesCompleted >= 4` برای LLM/عامل‌محور) | قواعد دروازه `CP7` در `cp8_cp9_admission.rego` |
| `MLS-AG-01` | L2 | عامل‌محور و MCP (`CP 7, 10`) | کلید توقف اضطراری (Kill switch)، اعتبارنامه‌های هویت غیرانسانی محدودشده به دامنه، `Intent Gate`، تفویض اختیار کراندار (`<= 4`) و نمونه‌برداری محدودشده MCP | قواعد `runtimeAgentConfig` در `cp8_cp9_admission.rego` + `MCP-SAMP-01` / `MCP-AUTHZ-01` |
| `MLS-AG-02` | L2 | یکپارچگی MCP (`MCP09`) | هش‌های SHA-256 تثبیت‌شده `tools/list` در `mcpSchemaHashes`، نقاط پایانی TLS/غیر-SSRF، صفر مسموم‌سازی ابزار/قاچاق برچسب یونیکد | قواعد `MCP` در `cp8_cp9_admission.rego` + `ai_security_scan.py --mcp --pins` |
| `MLS-AG-03` | L3 | مقاوم‌سازی عامل و MCP بر اساس AISVS | وقفه زمانی Fail-Closed در Intent Gate / PDP (`C9.5.8`)، مهارت‌های عامل تثبیت‌شده/بازبینی‌شده (`C9.3.10`–`14`)، پیکربندی راه‌اندازی مقید MCP (`C10.4.22`)، محافظ‌های `$ref` راه‌دور/عمق/فراخوانی محرمانه (`C10.4.13`–`18`)، و بازآزمایی ایمنی پس از کوانتیزه‌سازی (`C3.2.2`) | فیلدهای `pdpTimeoutFailClosed`، `skillsPinned`، `mcpLaunchConfigBound`، `mcpElicitationNoSecrets`، `quantizationReEvaluated` در `cp8_cp9_admission.rego` + `ai_security_scan.py` (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`) |
| `MLS-RT-01` | L1 | زمان اجرا و سرویس‌دهی (`CP 9, 10`) | کانتینر غیرروت، قابلیت‌های حذف‌شده، اسرار از طریق مخزن اسرار، ایزوله‌سازی شبکه اجراکننده محلی (`E.1.7`)، `rawPromptLoggingDisabled` + خوراک SIEM | `policies/k8s/inference_workload.rego` + `cp8_cp9_admission.rego` |
| `MLS-RT-02` | L2 | ایزوله‌سازی KV و استنتاج | افراز حافظه پنهان KV چندمستاجره و محافظ هم‌راستایی استفاده مجدد KV بین‌مدلی (`PromptPeek`/`KV-Cloak`/`VReparo`) | قواعد `inferenceConfig.crossModelKvCacheReuse` + `tenantKvPartitioned` |
| `MLS-TR-01` | L2 | آموزش توزیع‌شده (`E.1.8`) | ایزوله‌سازی شبکه جمعی (NCCL/RoCE)، تصدیق گره کارگر، امضای چک‌پوینت، منشأ داده‌های ترجیح و اعتبارسنجی میانی SFT-to-DPO | طرح‌واره `trainingClusterConfig` + قواعد `Pretraining-Distributed` در `cp8_cp9_admission.rego` |
| `MLS-TR-02` | L3 | آموزش توزیع‌شده (`E.1.8`) | برش نُرم گرادیان فعال و حسابداری حریم خصوصی تفاضلی (`DP-SGD`/`DP-DPO`) اعمال‌شده روی پیکره‌های حساس | `trainingClusterConfig.gradientClippingActive` و `dpTrainingApplied` |

> **یادداشت اعمال بلوغ:** در `policies/cp8_cp9_admission.rego`، بسته‌های شواهدی که `conformanceProfile.targetLevel >= 2` را ادعا می‌کنند باید `controlIds` غیرتهی از نوع `MLS-*` را اعلام کنند.

---

## ۲. نگاشت متقابل OWASP AISVS (`v1.01` و `1.02-dev`، `C1`–`C12` + `Appendix C`)

دوازده فصل راستی‌آزمایی **استاندارد راستی‌آزمایی امنیت هوش مصنوعی OWASP (`AISVS v1.01` و `1.02-dev`)** — به‌همراه `Appendix C: AI for Code Generation` — را به کنترل‌های چرخه حیات، فصل‌ها و بررسی‌های اجرایی MLSecOps نگاشت می‌کند.

| دسته AISVS | تمرکز AISVS (شناسه‌های `v1.01` / `1.02-dev`) | نقاط کنترلی MLSecOps | فصل‌ها و آرتیفکت‌های اصلی | راستی‌آزمایی اجرایی |
|---|---|---|---|---|
| **C1** یکپارچگی و ردیابی داده‌های آموزش | منشأ داده، مقاومت در برابر مسموم‌سازی، پالایش PII، تبارشناسی (`C1.1`–`C1.4`) | `CP 2, 4` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) | `cp4_dataAndRagAclGate`، `dataProvenance`، `preferenceDataProvenanceVerified` |
| **C2** اعتبارسنجی ورودی | فیلترینگ تزریق پرامپت، مقاوم‌سازی تجزیه‌گر، کران‌های ورودی مودالیته (`C2.1`–`C2.4`) | `CP 7, 10` | [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `ai_security_scan.py` (`MCP-UNI-01`، `MCP-POISON-01`، `MODEL-GGUF-SSTI`) |
| **C3** مدیریت چرخه حیات مدل و کنترل تغییر | آغاز تغییر، ارزیابی مجدد ایمنی پس از کوانتیزه‌سازی (`C3.2.2`)، بررسی هک پاداش RL (`C3.5.2`)، بازنشستگی | `CP 1, 5, 6, 7, 8, 9` | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [فصل ۶](../../chapters-fa/06-pipeline.md)، [فصل ۱۱](../../chapters-fa/11-governance-evidence.md) | `cp8_releaseDecisionGate.boundToCp9Digest`، `quantizationReEvaluated`، `intermediateStageValidated`، `rewardModelHackingChecked` |
| **C4** امنیت زیرساخت، پیکربندی و استقرار | ایزوله‌سازی سرویس‌دهی، بهداشت حافظه GPU، امنیت Pod، سیاست شبکه (`C4.3.6`–`C4.3.7`) | `CP 9, 10` | [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md)، [E.1.3](../../chapters-fa/17-appendix-e-implementation-reference.md#e13-llm-خودمیزبان-vllmkserve-روی-kubernetes)، [E.1.7](../../chapters-fa/17-appendix-e-implementation-reference.md#e17-استنتاج-محلی-توسعهدهنده-docker-model-runner) | `policies/k8s/inference_workload.rego`، `localRunnerConfig`، `collectiveNetworkIsolated` |
| **C5** کنترل دسترسی و هویت برای اجزای هوش مصنوعی و کاربران | اعتبارنامه‌های NHI محدودشده به دامنه، ACLهای بازیابی RAG، احراز هویت روی نقاط پایانی سرویس‌دهی | `CP 4, 8, 10` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md) | `scopedCredentialsRequired`، قاعده `VLLM_API_KEY`/`--api-key` در K8s، `MCP-AUTHZ-01` |
| **C6** امنیت زنجیره تأمین برای مدل‌ها | پویش سریال‌سازی وزن‌ها، AI-BOM، منشأ Cosign/`in-toto` | `CP 3, 5, 9` | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [`schemas/`](../../schemas/fa/README.md) | بررسی‌های `MODEL-*` (`PKL`، `ZIP`، `ST`، `ONNX`، `NPY`)، `mlsecops-attestation.v1.schema.json` |
| **C7** رفتار مدل، کنترل خروجی و تضمین ایمنی | جفت‌سازی امتناع کنش (`C7.1.3`)، نشت خروجی مارک‌داون/تصویر و هم‌شکل‌ها (`C7.3.3`–`3.4`)، استنادهای مبتنی بر بازیابی (`C7.4.2`) | `CP 7, 10` | [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `cp7_adversarialAndRedTeamGate` (`agentMisalignmentScore`، `redTeamPhasesCompleted`)، `MODEL-SSTI-01` |
| **C8** امنیت حافظه، جاسازی‌ها و پایگاه داده برداری | فراداده تغییرناپذیر ACL/مستاجر سند (`C8.1.2`)، قرنطینه جاسازی ناهنجار (`C8.2.2`)، پاک‌سازی پشتیبان | `CP 4, 7, 10` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۸](../../chapters-fa/08-agentic-ai-security.md) | `vectorIndexVersionHash`، `backupRevocationVerified`، `metadataTagsImmutable`، `embeddingAnomalyQuarantineActive`، `memoryProvenanceVerified`، `tenantKvPartitioned` |
| **C9** هماهنگ‌سازی و امنیت عامل‌محور | وقفه زمانی Fail-Closed در PDP دروازه قصد (`C9.5.8`)، مهارت‌های تثبیت‌شده/بازبینی‌شده (`C9.3.10`–`14`)، تفویض اختیار کراندار، کلیدهای توقف اضطراری HITL | `CP 7, 8, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [هم‌راستایی با AARM](AARM-ALIGNMENT.md) | `killSwitchEnabled`، `intentGateEnabled`، `pdpTimeoutFailClosed`، `skillsPinned`، `delegationDepthMax <= 4` |
| **C10** امنیت پروتکل زمینه مدل (MCP) | تثبیت طرح‌واره (`MCP09`)، ضد-DNS rebinding و توکن‌های مقید به فرستنده (`C10.3.3`، `C10.3.5`)، SSRF با `$ref` / DoS عمق (`C10.4.13`–`15`)، فراخوانی بدون راز (`C10.4.18`)، رضایت پیکربندی راه‌اندازی (`C10.4.22`) | `CP 7, 9, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۳](../../chapters-fa/13-case-studies.md) | `mcpSchemaHashes`، `mcpLaunchConfigBound`، `mcpElicitationNoSecrets`، `senderConstrainedTokensRequired`، `MCP-*` (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`، `MCP09-SHADOW-*`، `MCP-SSRF-01`) |
| **C11** استحکام خصمانه و مقاومت در برابر حمله | آزمون گریز/درب‌پشتی، کانال‌های جانبی KV، نمونه‌برداری کراندار (`C11.3.5`)، کران‌های گرادیان/ترجیح RLHF | `CP 2, 7` | [فصل ۳](../../chapters-fa/03-threat-landscape.md)، [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) | `gradientClippingActive`، `samplingParamsBounded`، `crossModelKvCacheReuse` + `kvAlignmentControlActive` |
| **C12** پایش، ثبت رخداد و تشخیص ناهنجاری | خوراک‌های AI SIEM، تله‌متری حافظ حریم خصوصی (بدون ثبت پرامپت خام)، محرک‌های IR | `CP 10` | [فصل ۱۰](../../chapters-fa/10-monitoring-soc-ir.md)، [E.5](../../chapters-fa/17-appendix-e-implementation-reference.md#e5-کتابچههای-عملیات-operational-playbooks) | `runtimeTelemetry.siemFeedActive`، `rawPromptLoggingDisabled` |
| **Appendix C** هوش مصنوعی برای تولید کد (`AC.1`–`AC.14`) | عامل‌های کدنویسی محدود به مخزن، پویش راز/PII در رونوشت نشست‌های IDE/عامل (`AC.3.7`، `AC.8`)، محافظ دستورهای `npx`/`uvx` تثبیت‌نشده | `CP 6, 8, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `ai_security_scan.py --mcp` (`MCP09-SHADOW-01`، `MCP-SEC-01`، `MCP-EXEC-01`) + `mcpLaunchConfigBound` |

---

## ۳. نگاشت متقابل معماری ۷ لایه CSA MAESTRO

پشته مدل‌سازی تهدید عامل‌محور هفت‌لایه **CSA MAESTRO (اتحادیه امنیت ابری)** را به کنترل‌های چرخه حیات MLSecOps نگاشت می‌کند.

| لایه MAESTRO | دامنه | کنترل‌ها و آرتیفکت‌های MLSecOps |
|---|---|---|
| **لایه ۱: مدل‌های پایه** | وزن‌های پایه، پایداری هم‌راستایی، ایمنی KV بین‌مدلی، درب‌پشتی‌های پیش‌آموزش/DPO | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [فصل ۷ ایمنی KV](../../chapters-fa/07-llm-rag-security.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) |
| **لایه ۲: عملیات داده** | تبارشناسی پیکره، طبقه‌بندی PII، ACLهای RAG، ابطال پشتیبان برداری، دادگان ترجیح | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، `CP 4`، `dataProvenance` |
| **لایه ۳: چارچوب‌های عامل** | Intent Gate، تفویض اختیار کراندار، یکپارچگی حافظه پایدار، `samplingBudgetCapped` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، `runtimeAgentConfig`، [هم‌راستایی با AARM](AARM-ALIGNMENT.md) |
| **لایه ۴: زیرساخت استقرار** | امنیت Pod کوبرنتیز، سرویس‌دهی غیرروت، ایزوله‌سازی جمعی NCCL، ایزوله‌سازی محلی DMR | [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md)، `policies/k8s/inference_workload.rego`، `localRunnerConfig` |
| **لایه ۵: ارزیابی و مشاهده‌پذیری** | دروازه‌های تیم قرمز (`CP 7`)، امتیازدهی ناهنجاری هم‌راستایی، تله‌متری SOC/SIEM حافظ حریم خصوصی | [فصل ۱۰](../../chapters-fa/10-monitoring-soc-ir.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md)، `runtimeTelemetry` |
| **لایه ۶: امنیت و انطباق** | پیوند رمزنگاری انتشار (`CP 8 ↔ CP 9`)، بسته شواهد، `in-toto` Statement v1، ISO 42001/27090 | [فصل ۶](../../chapters-fa/06-pipeline.md)، [فصل ۱۱](../../chapters-fa/11-governance-evidence.md)، [`mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) |
| **لایه ۷: اکوسیستم عامل** | رجیستری/تثبیت سرور MCP (`MCP09`)، بررسی‌های تصادم نام بین‌سروری، محافظ‌های SSRF/TLS ابزارهای بیرونی | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، `ai_security_scan.py --mcp`، `mcpSchemaHashes` |

---

## ۴. پل ISO/IEC 27090:2026، ISO/IEC 42001:2023، NIST AI RMF و MITRE ATLAS

| بند حاکمیت / ریسک | تمرکز ISO/IEC 27090:2026 | ISO/IEC 42001:2023 (AIMS) | کارکرد NIST AI RMF 1.0 | لنگر هسته MITRE ATLAS | نقطه کنترلی و راستی‌آزمایی MLSecOps |
|---|---|---|---|---|---|
| زمینه، دامنه و پاسخگویی | بند ۵ (اهداف امنیتی و زمینه) | بندهای ۴–۵ (زمینه، رهبری، نقش‌ها) | **Govern** (`GV-1`, `GV-3`) | — (مرز دامنه) | `CP 1` + `metadata.sharedResponsibilityRecord` |
| ارزیابی ریسک و مدل‌سازی تهدید | بندهای ۶.۲–۶.۵ (مسموم‌سازی، گریز، MIA، وارونه‌سازی) | بندهای ۶.۱، ۸.۲ (ارزیابی ریسک و پیامد) | **Map** (`MP-2`, `MP-4`, `MP-5`) | `AML.TA0002`, `AML.T0020`, `AML.T0015` | `CP 2, 3, 4` + [فصل ۲](../../chapters-fa/02-scope-risk-threat-model.md) + `E.3` |
| منشأ داده، ترجیح و زنجیره تأمین | بند ۶.۲ و پیوست B/C (داده و آموزش توزیع‌شده) | بند ۸.۴ و پیوست B.7 (مدیریت داده) | **Govern** (`GV-SC`) / **Map** | `AML.T0010`, `AML.T0018` | `CP 4, 5, 9` + `in-toto` v1 + بررسی‌های `MODEL-*` |
| اعتبارسنجی، آزمون خصمانه و بده‌بستان‌ها | بندهای ۶.۶–۶.۱۱ و بند ۷ (بده‌بستان‌های کاهش ریسک) | بندهای ۸.۳، ۹.۱ (راستی‌آزمایی و ارزیابی) | **Measure** (`MS-2`, `MS-4`) | `AML.T0043`, `AML.T0051`, `AML.T0054` | `CP 7` (`agentMisalignmentScore`، فازهای تیم قرمز) |
| پذیرش انتشار، SOC زمان اجرا و بهبود مستمر | پیوست A/B (استقرار و پایش زمان اجرا) | بندهای ۹.۲، ۱۰ (ممیزی و بهبود مستمر) | **Manage** (`MG-1`–`MG-4`) | `AML.TA0011`, `AML.T0040`, `AML.T0057` | `CP 8 ↔ CP 9` + `CP 10` (پلی‌بوک‌ها و تله‌متری `E.5`) |
