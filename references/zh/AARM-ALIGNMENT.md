# AARM 对齐

**AARM**（[Autonomous Action Runtime Management](https://aarm.dev/)）是[云安全联盟（Cloud Security Alliance）](https://cloudsecurityalliance.org/research/working-groups/autonomous-action-runtime-management-aarm)提出的一项开放系统规范，用于在运行时保护由 AI 驱动的操作——在执行前进行拦截、授权与审计。

本页将 AARM 概念映射到 **MLSecOps 参考模型与实践指南**的对应章节。本文档属于**补充性对齐参考**，并非官方 AARM 文档或合规声明。有关规范性要求，请参阅 [AARM 规范](https://aarm.dev/spec)。

---

## 映射关系

| AARM | MLSecOps |
|------|----------|
| 运行时授权（Runtime Authorization） | [第 8 章 — 智能体 AI 安全](../../chapters-zh/08-agentic-ai-security.md) |
| 上下文（Context） | [第 7 章](../../chapters-zh/07-llm-rag-security.md)（检索 / 提示词上下文）· [第 8 章](../../chapters-zh/08-agentic-ai-security.md)（智能体记忆）· [第 11 章 — 证据包](../../chapters-zh/11-governance-evidence.md#什么是-evidence-pack)（审计凭据） |
| 意图（Intent） | [Intent Gate](../../chapters-zh/08-agentic-ai-security.md#intent-gate)（第 8 章） |
| 运行时监控（Runtime Monitoring） | [第 10 章 — 监控、SOC 与事件响应](../../chapters-zh/10-monitoring-soc-ir.md) |
| 威胁模型（Threat Model） | [第 2 章 — 范围与威胁模型](../../chapters-zh/02-scope-risk-threat-model.md) |
| 实现（Implementation） | [附录 E — 实现参考](../../chapters-zh/17-appendix-e-implementation-reference.md) |

---

## AARM 要求（快速交叉索引）

| AARM 要求 | MLSecOps 对应位置 |
|------------------|------------------|
| R1 执行前拦截 | 第 8 章 — Intent Gate、工具策略 |
| R2 上下文累积 | 第 7 章、第 8 章 |
| R3 策略与意图对齐 | 第 8 章 — Intent Gate |
| R4 授权决策（allow / deny / modify / step-up / defer） | 第 8 章 — 人在回路（HITL）、受限作用域工具 |
| R5 防篡改凭据 | 第 11 章 — 证据包 |
| R6 身份绑定 | 第 2 章、第 8 章 |
| R7 语义距离 / 意图漂移（扩展） | 第 8 章、第 10 章 |
| R8 遥测导出（扩展） | 第 10 章 |
| R9 最小权限强制执行（扩展） | 第 8 章 — 受限作用域工具、MCP |

---

## 相关框架

- OWASP 智能体安全倡议（Agentic Security Initiative）— [第 8 章](../../chapters-zh/08-agentic-ai-security.md)
- OWASP AI Exchange — [第 1 章](../../chapters-zh/01-intro.md#与-owasp-ai-exchange-的关系)
- CSA MAESTRO — [第 15 章参考文献](../../chapters-zh/15-conclusion-appendix.md#参考文献)

---

*对齐页面 · MLSecOps 参考模型与实践指南 · 非 AARM 合规声明*
