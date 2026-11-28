# 设计——参与者与操作

本仓库发布的是**参考模型、运维手册与可执行参考示例**（JSON Schema、OPA/Conftest 策略以及只读静态验证辅助工具），而非托管的运行时服务。下述系统指的是本项目本身（编写、自动化验证、构建、发布与托管）。

## 参与者

| 参与者 | 角色 |
|-------|------|
| **读者与采用者** | 通过 [GitHub Pages](https://mhaghighian.github.io/MLSecOps/) 或 `chapters-en/` 中的 Markdown 阅读指南，并适配示例 `schemas/`、`policies/` 和 `scripts/`。 |
| **贡献者** | 通过 fork + pull request 提出修改建议（[CONTRIBUTING.md](CONTRIBUTING.md)、[DCO.md](DCO.md)）。 |
| **仓库所有者 / 维护者** | 负责合并策略、版本发布、安全联系与 GitHub 管理（[GOVERNANCE.md](GOVERNANCE.md)）。 |
| **GitHub Actions** | 自动化执行 Schema/Conftest/扫描器/MkDocs 验证、依赖审计、Pages 部署、发布签名以及 DOCX/PDF 构建（[`.github/workflows/`](../../.github/workflows/)）。 |
| **Zenodo**（可选） | 在发布 GitHub Release 时进行 DOI 归档存证。 |

## 操作流程（正常路径）

```text
Contributor  --PR-->  DCO check + docs-check (JSON Schema, Conftest v0.71.1,
                      unittest, ai_security_scan.py, verify_repo --with-mkdocs)
                         |
                         v
                   Maintainer review -> merge to main
                         |
          +--------------+--------------+
          v                             v
   docs-check (strict CI)        Pages build + deploy
          |                             |
          v                             v
   status on PR/main              public documentation site
```

**发布路径：** 维护者为版本打标 → `create-release` 生成并使用 Cosign 签名 `SHA256SUMS`（[RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md)）→ `handbook-artifacts` 构建 DOCX/PDF（`HANDBOOK-SHA256SUMS.txt`）并附加到草稿发布中 → 维护者按 [RELEASING.md](RELEASING.md) 正式发布。

## 依赖监控

手册构建依赖（`requirements-pages.txt`、`scripts/requirements-docx.txt`）由 **`pip-audit`**（`.github/workflows/dependency-audit.yml`）在相关 PR 上及每周定期扫描。参考运行时检查（`scripts/ai_security_scan.py`）严格依赖 Python 3.12 标准库（零外部软件包）。**保持禁用 Dependabot 自动 PR**（与 #21 相同的运维决策）：由维护者通过手动 PR 处理 Action 与版本固定更新，避免 PR 噪音。

## 信任边界

- 公开内容、模式、策略与 CI 工作流均存放在此 git 仓库中。  
- 机密信息（例如 Search Console 验证令牌）使用 **GitHub Actions secrets**，绝不提交到仓库文件中（[SECURITY.md](SECURITY.md)）。  
- `scripts/ai_security_scan.py` 严格作为零执行文件头/操作码/JSON 检查器运行（通过标准库 `pickletools`、`zipfile`、`json`、`struct` 进行 `O(header)` 切片读取），因此扫描不受信任的模型权重或 MCP 配置时绝不会调用 `pickle.loads` 或派生执行 MCP 服务器命令。  
- 参考**策略即代码（Policy-as-Code）**示例（`policies/` + `policies/k8s/`）与 Evidence Pack 模式（`schemas/`）用于演示准入/发布门禁，而非托管的执行服务。
