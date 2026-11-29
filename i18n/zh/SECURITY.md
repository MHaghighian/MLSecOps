# 安全策略

## 报告漏洞

如果您**在本仓库中**发现安全问题（例如暴露的凭据、章节中的恶意内容，或文档构建脚本中的漏洞），请**不要**在公开 Issue 中附带漏洞利用细节。

**首选报告渠道（按优先顺序）：**

1. [GitHub 私有漏洞报告](https://github.com/MHaghighian/MLSecOps/security/advisories/new)（Security Advisories）——首选  
2. 通过 [mhsec.me](https://mhsec.me) 或 [MHaghighian](https://github.com/MHaghighian) 的 GitHub 个人主页上列出的邮箱私下联系仓库所有者，并附上影响说明与复现步骤

### 响应目标（协调漏洞披露）

| 步骤 | 目标 |
|------|------|
| 确认收到 | **7 天**内 |
| 初步评估 / 分诊 | **14 天**内 |
| 修复或发布公开安全公告（如适用） | 与报告者协调；时间线取决于严重程度 |

我们遵循**协调披露**原则。在公开讨论漏洞利用细节之前，请给予我们合理的处理窗口。

## 漏洞公开披露

**本仓库**中已确认的漏洞将通过以下方式发布：

- [GitHub Security Advisories](https://github.com/MHaghighian/MLSecOps/security/advisories)（在就披露达成一致后发布公开安全公告），以及/或  
- [CHANGELOG.md](CHANGELOG.md) / 相关 GitHub Release 中的说明  

如果 Advisories 列表为空，则表示截至目前尚无已发布的公告——这意味着尚未有漏洞被确认为可公开发布，而非漏洞报告渠道已关闭。

## 适用范围

本策略涵盖 **MLSecOps 参考模型与实践指南仓库**——包括本仓库中的 Markdown 内容、Evidence Pack 模式（`schemas/`）、OPA/Conftest 策略（`policies/`）、配套 Python 验证/扫描脚本（`scripts/` + `tests/`）、发布资产以及 GitHub Actions 工作流。

本策略**不**涵盖：

- 指南中提及的第三方工具或供应商  
- 您使用本指南部署的 AI 系统、模型或 API  

对于**您自己的**生产 AI 系统中的漏洞，请维护您自己的披露策略（参见第 11 章）。

## 安全评估（本仓库）

**本仓库**最可能出现或影响最大的问题（而非读者部署环境中的问题）：

| 风险 | 影响 | 缓解措施 |
|------|------|------------|
| 章节 / 模式 / 策略中存在恶意或误导性内容 | 损害读者利益 / 破坏控制措施 | PR 评审、引用溯源、DCO 检查、Conftest + 模式 + 单元测试 CI |
| 配套扫描工具中的不安全反序列化 | 静态检查期间在主机上执行代码 | `scripts/ai_security_scan.py` 采用零执行标准库解析器设计（不使用 `pickle.loads`，采用有界 `O(header)` 读取） |
| GitHub 账号或 Actions 机密信息泄露 | 网站被篡改、机密信息泄露 | 仅所有者拥有管理员权限；机密信息仅存于 Actions；GitHub 启用 MFA |
| MkDocs / pip / CI 工具链的供应链问题 | 网站受损或 CI 被攻陷 | 固定 Conftest SHA-256；**`pip-audit`** 工作流（PR + 每周定时）；由维护者评审版本固定更新 |
| git 历史记录中泄露凭据 | 未授权访问 | 仓库中不存放机密信息；一旦暴露立即轮换（[GOVERNANCE.md](GOVERNANCE.md)） |

针对 AI 系统的更深入产品威胁建模是本指南本身的主题（例如第 2–3 章、第 6–8 章），而非本仓库中的运行时服务。系统参与者详见 [DESIGN.md](DESIGN.md)。

## 机密信息与凭据

- **不要**提交 API 密钥、令牌、私钥或 `.env` 文件。  
- CI 机密信息（如有）仅存放在 **GitHub Actions secrets** / 环境中。  
- 轮换任何可能已暴露的凭据；如影响不明确，请提交私有安全公告。  
- 协作者默认不授予机密信息访问权限（[GOVERNANCE.md](GOVERNANCE.md)）。

## 受支持的版本

| 版本 | 支持状态 |
|---------|-----------|
| v2.0.0 | 是 |
| v1.4.0 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.3.0 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.2.1 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.2.0 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.1.3 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.1.2 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.1.1 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.1.0 | 是——仅安全修复；如需最新内容请使用 v2.0.0 |
| v1.0.x | 是——仅安全修复；如需最新内容请使用 v2.0.0 |

较早的草稿标签可能不会收到更新；当某条版本线不再受支持时，将在此处及发布说明中声明。

## 读者模板（可选）

各组织可参考以下大纲，为模型/API 漏洞披露进行适配：

```text
Contact: security@example.com
Policy: https://example.com/.well-known/security.txt
Scope: Production inference APIs and published model artifacts
Out of scope: Third-party tools listed in the guide (report to vendors directly)
```
