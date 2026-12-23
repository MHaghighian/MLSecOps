# هم‌راستایی با استانداردها و پروفایل انطباق

این مرجع نگاشت دقیق بندبه‌بند **مدل مرجع و راهنمای عملی MLSecOps** با استانداردهای بین‌المللی امنیت هوش مصنوعی را در کنار **پروفایل انطباق MLSecOps (`MLS-*`)** (راستی‌آزمایی‌پذیر به‌صورت ماشینی) یکجا ارائه می‌دهد.

> **یادداشت مرزی:** این سند یک نگاشت مستقل جامعه‌محور و اسکیمای فنی انطباق است؛ گواهینامه رسمی، بازنشر استاندارد دارای حق نشر `ISO` (متن `ISO/IEC` فقط بر اساس موضوع بند ارجاع داده شده است) یا نظر حقوقی انطباق **محسوب نمی‌شود**.

---

## ۱. پروفایل انطباق MLSecOps (سطوح ۱–۳ `MLS-*`)

کنترل‌ها برای هر انتشار در بخش `conformanceProfile` بسته شواهد (`profileVersion`، `targetLevel` `1 | 2 | 3`، `controlIds`) تعریف‌شده در [`schemas/evidence-pack.schema.json`](../../schemas/evidence-pack.schema.json) اعلام می‌شوند و می‌توان آن‌ها را در یک پاکت استاندارد **`https://in-toto.io/Statement/v1`** ([`schemas/mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json)) بسته‌بندی کرد.

| شناسه کنترل | حداقل سطح | دامنه | الزام فنی | نحوه اعمال اجرایی |
|---|---|---|---|---|
| `MLS-DT-01` | L1 | داده و RAG (`CP 4`) | ثبت `URI` منشأ داده (`Lineage`)، کلاس حساسیت و قبولی اسکن `PII` پیش از آموزش یا ورود به سیستم | `cp4_dataAndRagAclGate.status == "PASS"`، `dataProvenance.piiScanResult` |
| `MLS-DT-02` | L2 | داده و RAG (`CP 4`) | ردیابی هش ایندکس دیتابیس برداری؛ حذف و ابطال داده شامل رپلیکاها، پشتیبان‌های سرد و اسنپ‌شات‌ها (`Snapshots`) هم بشود | `cp8_cp9_admission.rego` در صورت تنظیم `vectorIndexVersionHash` مقدار `backupRevocationVerified != false` را بررسی می‌کند |
| `MLS-SC-01` | L1 | زنجیره تأمین (`CP 5, 9`) | قفل‌کردن و پیوند هش `SHA-256` وزن‌ها بین تأیید `CP 8` و پذیرش `CP 9` (`configSnapshotHash` برای `Managed-API`) | برابری `boundToCp9Digest` در `cp8_cp9_admission.rego` + `cp9_checkpointVerified` |
| `MLS-SC-02` | L2 | زنجیره تأمین (`CP 5, 6`) | مؤلفه‌های `CycloneDX AI-BOM` با هش معتبر `SHA-256` (ممنوعیت `MD5`/`SHA-1`)، نبود `aisbom:unreadable` و اسکن ایستای فایل مدل | قواعد `components` در `cp8_cp9_admission.rego` + `ai_security_scan.py --model` (`MODEL-*`) |
| `MLS-SC-03` | L3 | زنجیره تأمین (`CP 8, 9`) | بسته‌بندی بسته شواهد انتشار در `in-toto` v1 Statement امضاشده + `DSSE` (`application/vnd.in-toto+json`)، مجموعه‌های گام `Witness` / مخزن گراف `Archivista` و تأییدیه منشأ `TEE` | `mlsecops-attestation.v1.schema.json`، `dsse-envelope.v1.schema.json`، `--emit-dsse`، `policies/witness/mlsecops-witness-policy.json`، [INTOTO-WITNESS-ARCHIVISTA](INTOTO-WITNESS-ARCHIVISTA.md) |
| `MLS-CP-01` | L1 | گیت‌های چرخه عمر (`CP 1–8`) | مشخص‌بودن افراد پاسخگو در `sharedResponsibilityRecord` (`modelOwner`، `platformOwner`، `socOwner`) + گیت‌های مسدودکننده `CP 4 / 7 / 8` | قواعد مالکیت و گیت در `cp8_cp9_admission.rego` |
| `MLS-CP-02` | L2 | اعتبارسنجی (`CP 7`) | حد نصاب عددی ارزیابی خصمانه / تیم قرمز (`agentMisalignmentScore <= 0.15`، `redTeamPhasesCompleted >= 4` برای `LLM`/سیستم‌های ایجنتی) | قواعد گیت `CP7` در `cp8_cp9_admission.rego` |
| `MLS-AG-01` | L2 | سیستم‌های ایجنتی و MCP (`CP 7, 10`) | فعال‌بودن `Kill Switch`، اطلاعات احراز هویت (`Credentials`) محدود به دامنه برای هویت غیرانسانی، `Intent Gate`، عمق تفویض اختیار محدود (`<= 4`) و نمونه‌برداری سقف‌دار `MCP` | قواعد `runtimeAgentConfig` در `cp8_cp9_admission.rego` + `MCP-SAMP-01` / `MCP-AUTHZ-01` |
| `MLS-AG-02` | L2 | یکپارچگی MCP (`MCP09`) | قفل‌کردن هش `SHA-256` اسکیمای `tools/list` در `mcpSchemaHashes`، استفاده از `TLS` بدون ریسک `SSRF`، صفر بودن مسموم‌سازی ابزار و قاچاق تگ یونیکد | قواعد `MCP` در `cp8_cp9_admission.rego` + `ai_security_scan.py --mcp --pins` |
| `MLS-AG-03` | L3 | مقاوم‌سازی ایجنت و MCP بر اساس AISVS | توقف امن (`Fail-Closed`) هنگام تایم‌اوت در `Intent Gate` / `PDP` (`C9.5.8`)، قفل‌کردن و بازبینی مهارت‌های ایجنت (`C9.3.10`–`14`)، قفل‌کردن پیکربندی راه‌اندازی `MCP` (`C10.4.22`)، گاردریل‌های `$ref` از راه دور، عمق اسکیما و جلوگیری از دریافت اسرار (`Secrets`) در فراخوانی تعاملی (`C10.4.13`–`18`)، و ارزیابی مجدد ایمنی پس از کوانتیزه‌سازی (`C3.2.2`) | فیلدهای `pdpTimeoutFailClosed`، `skillsPinned`، `mcpLaunchConfigBound`، `mcpElicitationNoSecrets`، `quantizationReEvaluated` در `cp8_cp9_admission.rego` + `ai_security_scan.py` (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`) |
| `MLS-RT-01` | L1 | زمان اجرا و سرویس‌دهی (`CP 9, 10`) | کانتینر غیرروت، حذف `capabilities` اضافی، تزریق اسرار (`Secrets`) از مخزن امن، ایزوله‌سازی شبکه اجراکننده محلی (`E.1.7`)، `rawPromptLoggingDisabled` + ارسال لاگ به `SIEM` | `policies/k8s/inference_workload.rego` + `cp8_cp9_admission.rego` |
| `MLS-RT-02` | L2 | ایزوله‌سازی KV و استنتاج | جداسازی کش `KV` در استقرار چندسازمانی (`Multi-tenant`) و گاردریل هم‌راستایی برای استفاده مجدد از `KV` بین مدل‌های مختلف (`PromptPeek`/`KV-Cloak`/`VReparo`) | قواعد `inferenceConfig.crossModelKvCacheReuse` + `tenantKvPartitioned` |
| `MLS-TR-01` | L2 | آموزش توزیع‌شده (`E.1.8`) | ایزوله‌سازی شبکه ارتباطی جمعی (`NCCL`/`RoCE`)، تأییدیه رمزنگاری‌شده (`Attestation`) نودهای کارگر، امضای چک‌پوینت، احراز منشأ داده‌های ترجیح و اعتبارسنجی مرحله میانی `SFT-to-DPO` | اسکیمای `trainingClusterConfig` + قواعد `Pretraining-Distributed` در `cp8_cp9_admission.rego` |
| `MLS-TR-02` | L3 | آموزش توزیع‌شده (`E.1.8`) | فعال بودن برش نُرم گرادیان و حسابداری حریم خصوصی تفاضلی (`DP-SGD`/`DP-DPO`) روی دیتاست‌های حساس | `trainingClusterConfig.gradientClippingActive` و `dpTrainingApplied` |

> **یادداشت بلوغ:** در `policies/cp8_cp9_admission.rego`، هر بسته شواهدی که `conformanceProfile.targetLevel >= 2` اعلام کند باید آرایه غیرتهی از شناسه‌های کنترل `MLS-*` را در `controlIds` داشته باشد.

---

## ۲. نگاشت متقابل OWASP AISVS (`v1.01` و `1.02-dev`، `C1`–`C12` + `Appendix C`)

این جدول دوازده فصل **استاندارد راستی‌آزمایی امنیت هوش مصنوعی `OWASP` (`AISVS v1.01` و `1.02-dev`)** را — همراه با `Appendix C: AI for Code Generation` — با کنترل‌های چرخه عمر (`Lifecycle`)، فصل‌ها و بررسی‌های اجرایی `MLSecOps` تطبیق می‌دهد.

| دسته AISVS | تمرکز AISVS (شناسه‌های `v1.01` / `1.02-dev`) | نقاط کنترلی MLSecOps | فصل‌ها و منابع اصلی | راستی‌آزمایی اجرایی |
|---|---|---|---|---|
| **C1** یکپارچگی و ردیابی داده‌های آموزش | منشأ داده (`Lineage`)، مقاومت در برابر مسموم‌سازی، پالایش `PII` (`C1.1`–`C1.4`) | `CP 2, 4` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) | `cp4_dataAndRagAclGate`، `dataProvenance`، `preferenceDataProvenanceVerified` |
| **C2** اعتبارسنجی ورودی | فیلتر تزریق پرامپت (`Prompt Injection`)، مقاوم‌سازی پارسر، محدودیت ورودی در مودالیته‌های مختلف (`C2.1`–`C2.4`) | `CP 7, 10` | [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `ai_security_scan.py` (`MCP-UNI-01`، `MCP-POISON-01`، `MODEL-GGUF-SSTI`) |
| **C3** مدیریت چرخه عمر مدل و کنترل تغییر | ثبت تغییر، ارزیابی مجدد ایمنی پس از کوانتیزه‌سازی (`C3.2.2`)، بررسی هک پاداش در `RL` (`C3.5.2`)، بازنشستگی مدل | `CP 1, 5, 6, 7, 8, 9` | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [فصل ۶](../../chapters-fa/06-pipeline.md)، [فصل ۱۱](../../chapters-fa/11-governance-evidence.md) | `cp8_releaseDecisionGate.boundToCp9Digest`، `quantizationReEvaluated`، `intermediateStageValidated`، `rewardModelHackingChecked` |
| **C4** امنیت زیرساخت، پیکربندی و استقرار | ایزوله‌سازی سرویس‌دهی، بهداشت حافظه `GPU`، امنیت `Pod`، سیاست شبکه (`C4.3.6`–`C4.3.7`) | `CP 9, 10` | [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md)، [E.1.3](../../chapters-fa/17-appendix-e-implementation-reference.md#e13-llm-خودمیزبان-vllmkserve-روی-kubernetes)، [E.1.7](../../chapters-fa/17-appendix-e-implementation-reference.md#e17-استنتاج-محلی-توسعهدهنده-docker-model-runner) | `policies/k8s/inference_workload.rego`، `localRunnerConfig`، `collectiveNetworkIsolated` |
| **C5** کنترل دسترسی و هویت برای اجزای هوش مصنوعی و کاربران | اطلاعات احراز هویت (`Credentials`) محدود برای `NHI`، `ACL`های بازیابی `RAG`، احراز هویت روی اندپوینت‌های سرویس‌دهی | `CP 4, 8, 10` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md) | `scopedCredentialsRequired`، قاعده `VLLM_API_KEY`/`--api-key` در K8s، `MCP-AUTHZ-01` |
| **C6** امنیت زنجیره تأمین برای مدل‌ها | اسکن سریال‌سازی وزن‌ها، `AI-BOM`، تأیید منشأ با `Cosign`/`in-toto` | `CP 3, 5, 9` | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [`schemas/`](../../schemas/fa/README.md) | بررسی‌های `MODEL-*` (`PKL`، `ZIP`، `ST`، `ONNX`، `NPY`)، `mlsecops-attestation.v1.schema.json` |
| **C7** رفتار مدل، کنترل خروجی و تضمین ایمنی | جفت‌سازی امتناع و اقدام (`C7.1.3`)، جلوگیری از نشت داده در خروجی مارک‌داون/تصویر و حروف هم‌شکل (`C7.3.3`–`3.4`)، ارجاعات مبتنی بر بازیابی (`C7.4.2`) | `CP 7, 10` | [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `cp7_adversarialAndRedTeamGate` (`agentMisalignmentScore`، `redTeamPhasesCompleted`)، `MODEL-SSTI-01` |
| **C8** امنیت حافظه، امبدینگ‌ها و پایگاه داده برداری | تغییرناپذیر بودن متادیتای `ACL`/تیم روی اسناد (`C8.1.2`)، قرنطینه امبدینگ‌های (`Embeddings`) مشکوک (`C8.2.2`)، پاک‌سازی پشتیبان‌ها | `CP 4, 7, 10` | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [فصل ۸](../../chapters-fa/08-agentic-ai-security.md) | `vectorIndexVersionHash`، `backupRevocationVerified`، `metadataTagsImmutable`، `embeddingAnomalyQuarantineActive`، `memoryProvenanceVerified`، `tenantKvPartitioned` |
| **C9** هماهنگ‌سازی و امنیت سیستم‌های ایجنتی | تایم‌اوت `Fail-Closed` در `PDP` مربوط به `Intent Gate` (`C9.5.8`)، مهارت‌های قفل‌شده و بازبینی‌شده (`C9.3.10`–`14`)، تفویض اختیار محدود، `Kill Switch` و `HITL` | `CP 7, 8, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [هم‌راستایی با AARM](AARM-ALIGNMENT.md) | `killSwitchEnabled`، `intentGateEnabled`، `pdpTimeoutFailClosed`، `skillsPinned`، `delegationDepthMax <= 4` |
| **C10** امنیت پروتکل زمینه مدل (MCP) | قفل‌کردن هش اسکیما (`MCP09`)، محافظت در برابر `DNS rebinding` و توکن‌های مقید به فرستنده (`C10.3.3`، `C10.3.5`)، مقابله با `SSRF` در `$ref` و `DoS` عمق اسکیما (`C10.4.13`–`15`)، جلوگیری از درخواست اسرار (`Secrets`) (`C10.4.18`)، رضایت پیکربندی راه‌اندازی (`C10.4.22`) | `CP 7, 9, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۳](../../chapters-fa/13-case-studies.md) | `mcpSchemaHashes`، `mcpLaunchConfigBound`، `mcpElicitationNoSecrets`، `senderConstrainedTokensRequired`، `MCP-*` (`MCP-REF-01`، `MCP-SCHEMADEPTH-01`، `MCP-ELICIT-01`، `MCP09-SHADOW-*`، `MCP-SSRF-01`) |
| **C11** استحکام خصمانه و مقاومت در برابر حمله | آزمون جیلبریک و درِ پشتی (`Backdoor`)، کانال‌های جانبی `KV`، نمونه‌برداری محدود (`C11.3.5`)، کران‌های گرادیان و ترجیح `RLHF` | `CP 2, 7` | [فصل ۳](../../chapters-fa/03-threat-landscape.md)، [فصل ۷](../../chapters-fa/07-llm-rag-security.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) | `gradientClippingActive`، `samplingParamsBounded`، `crossModelKvCacheReuse` + `kvAlignmentControlActive` |
| **C12** پایش، ثبت رخداد و تشخیص ناهنجاری | ارسال لاگ به `AI SIEM`، تله‌متری با حفظ حریم خصوصی (بدون ثبت پرامپت خام)، تریگرهای پاسخ به رخداد (`IR`) | `CP 10` | [فصل ۱۰](../../chapters-fa/10-monitoring-soc-ir.md)، [E.5](../../chapters-fa/17-appendix-e-implementation-reference.md#e5-کتابچههای-عملیات-operational-playbooks) | `runtimeTelemetry.siemFeedActive`، `rawPromptLoggingDisabled` |
| **Appendix C** هوش مصنوعی برای تولید کد (`AC.1`–`AC.14`) | محدود کردن ایجنت‌های کدنویسی به مخزن، اسکن اسرار (`Secrets`) و `PII` در لاگ نشست‌های `IDE`/ایجنت (`AC.3.7`، `AC.8`)، گاردریل دستورات `npx`/`uvx` بدون نسخه قفل‌شده | `CP 6, 8, 10` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md) | `ai_security_scan.py --mcp` (`MCP09-SHADOW-01`، `MCP-SEC-01`، `MCP-EXEC-01`) + `mcpLaunchConfigBound` |

---

## ۳. نگاشت متقابل معماری ۷ لایه CSA MAESTRO

پشته مدل‌سازی تهدید هفت‌لایه **CSA MAESTRO (`Cloud Security Alliance`)** برای سیستم‌های ایجنتی در جدول زیر با کنترل‌های چرخه عمر `MLSecOps` تطبیق داده شده است:

| لایه MAESTRO | دامنه | کنترل‌ها و منابع MLSecOps |
|---|---|---|
| **لایه ۱: مدل‌های پایه** | وزن‌های پایه، پایداری هم‌راستایی، ایمنی کش `KV` بین‌مدلی، درهای پشتی پیش‌آموزش/`DPO` | [فصل ۵](../../chapters-fa/05-model-artifact-supply-chain.md)، [فصل ۷ ایمنی KV](../../chapters-fa/07-llm-rag-security.md)، [E.1.8](../../chapters-fa/17-appendix-e-implementation-reference.md#e18-پیشآموزش-و-خوشه-تنظیم-دقیق-توزیعشده-ddp-fsdp-rlhf-dpo) |
| **لایه ۲: عملیات داده** | منشأ داده (`Lineage`)، طبقه‌بندی `PII`، `ACL`های `RAG`، ابطال پشتیبان‌های برداری، دیتاست‌های ترجیح | [فصل ۴](../../chapters-fa/04-data-security-privacy.md)، `CP 4`، `dataProvenance` |
| **لایه ۳: چارچوب‌های ایجنتی** | `Intent Gate`، تفویض اختیار محدود، یکپارچگی حافظه پایدار، `samplingBudgetCapped` | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، `runtimeAgentConfig`، [هم‌راستایی با AARM](AARM-ALIGNMENT.md) |
| **لایه ۴: زیرساخت استقرار** | امنیت `Pod` کوبرنتیز، سرویس‌دهی غیرروت، ایزوله‌سازی شبکه جمعی `NCCL`، ایزوله‌سازی محلی `DMR` | [فصل ۱۶](../../chapters-fa/16-kubernetes-deployment-reference.md)، `policies/k8s/inference_workload.rego`، `localRunnerConfig` |
| **لایه ۵: ارزیابی و مشاهده‌پذیری** | گیت‌های تیم قرمز (`CP 7`)، امتیازدهی ناهنجاری هم‌راستایی، تله‌متری `SOC`/`SIEM` با حفظ حریم خصوصی | [فصل ۱۰](../../chapters-fa/10-monitoring-soc-ir.md)، [فصل ۱۲](../../chapters-fa/12-threat-control-tools-map.md)، `runtimeTelemetry` |
| **لایه ۶: امنیت و انطباق** | پیوند هش انتشار (`CP 8 ↔ CP 9`)، بسته شواهد، `in-toto` Statement v1، `ISO 42001/27090` | [فصل ۶](../../chapters-fa/06-pipeline.md)، [فصل ۱۱](../../chapters-fa/11-governance-evidence.md)، [`mlsecops-attestation.v1.schema.json`](../../schemas/mlsecops-attestation.v1.schema.json) |
| **لایه ۷: اکوسیستم ایجنت** | رجیستری و قفل‌کردن هش سرور `MCP` (`MCP09`)، تشخیص تصادم نام بین سرورها، گاردریل‌های `SSRF`/`TLS` ابزارهای بیرونی | [فصل ۸](../../chapters-fa/08-agentic-ai-security.md)، `ai_security_scan.py --mcp`، `mcpSchemaHashes` |

---

## ۴. پل ISO/IEC 27090:2026، ISO/IEC 42001:2023، NIST AI RMF و MITRE ATLAS

| بند حاکمیت / ریسک | تمرکز ISO/IEC 27090:2026 | ISO/IEC 42001:2023 (AIMS) | کارکرد NIST AI RMF 1.0 | لنگر هسته MITRE ATLAS | نقطه کنترلی و راستی‌آزمایی MLSecOps |
|---|---|---|---|---|---|
| زمینه، دامنه و پاسخگویی | بند ۵ (اهداف امنیتی و زمینه) | بندهای ۴–۵ (زمینه، رهبری، نقش‌ها) | **Govern** (`GV-1`, `GV-3`) | — (مرز دامنه) | `CP 1` + `metadata.sharedResponsibilityRecord` |
| ارزیابی ریسک و مدل‌سازی تهدید | بندهای ۶.۲–۶.۵ (مسموم‌سازی، گریز، `MIA`، وارونه‌سازی) | بندهای ۶.۱، ۸.۲ (ارزیابی ریسک و پیامد) | **Map** (`MP-2`, `MP-4`, `MP-5`) | `AML.TA0002`, `AML.T0020`, `AML.T0015` | `CP 2, 3, 4` + [فصل ۲](../../chapters-fa/02-scope-risk-threat-model.md) + `E.3` |
| منشأ داده، ترجیح و زنجیره تأمین | بند ۶.۲ و پیوست B/C (داده و آموزش توزیع‌شده) | بند ۸.۴ و پیوست B.7 (مدیریت داده) | **Govern** (`GV-SC`) / **Map** | `AML.T0010`, `AML.T0018` | `CP 4, 5, 9` + `in-toto` v1 + بررسی‌های `MODEL-*` |
| اعتبارسنجی، آزمون خصمانه و بده‌بستان‌ها | بندهای ۶.۶–۶.۱۱ و بند ۷ (بده‌بستان‌های کاهش ریسک) | بندهای ۸.۳، ۹.۱ (راستی‌آزمایی و ارزیابی) | **Measure** (`MS-2`, `MS-4`) | `AML.T0043`, `AML.T0051`, `AML.T0054` | `CP 7` (`agentMisalignmentScore`، فازهای تیم قرمز) |
| پذیرش انتشار، SOC زمان اجرا و بهبود مستمر | پیوست A/B (استقرار و پایش زمان اجرا) | بندهای ۹.۲، ۱۰ (ممیزی و بهبود مستمر) | **Manage** (`MG-1`–`MG-4`) | `AML.TA0011`, `AML.T0040`, `AML.T0057` | `CP 8 ↔ CP 9` + `CP 10` (پلی‌بوک‌های عملیاتی و تله‌متری `E.5`) |
