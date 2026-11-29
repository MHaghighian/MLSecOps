# 治理

## 项目定位

**MLSecOps 参考模型与实践指南**是在 GitHub 上维护的独立开源**参考模型与实践指南**。它**不是**：

- 来自 OpenSSF、OWASP、NIST、ISO 或欧盟的官方标准
- 经过认证的合规产品或法律建议
- 与案例研究中提及的雇主或供应商存在隶属关系

## 与 OpenSSF MLSecOps 的关系

*MLSecOps* 这一术语见于 [OpenSSF Secure MLOps 白皮书（2025）](https://openssf.org/wp-content/uploads/2025/08/OpenSSF_MLSecOps_Whitepaper.pdf)。**本仓库并非 OpenSSF 项目。** 我们将 OpenSSF 作为一手参考文献引用，并在第 11 章映射生命周期阶段；如需 OpenSSF 的规范性架构，请参阅其官方出版物及 [ossf/ai-ml-security](https://github.com/ossf/ai-ml-security)。

## 拥有敏感资源访问权限的成员

本项目的敏感资源包括：GitHub 仓库管理员设置、Actions secrets、Pages 部署环境、版本发布权限以及安全公告管理。

| 人员 | GitHub | 权限 |
|--------|--------|--------|
| Moslem Haghighian | [@MHaghighian](https://github.com/MHaghighian) | 仓库所有者 / 管理员（所有敏感资源） |

除非经评审后在此列出，否则其他任何账号均不持有管理员或机密信息访问权限。协作者遵循**最小权限原则**（通常通过邀请授予 triage/write 权限），默认不授予管理员或机密信息权限。

## 角色与职责

| 角色 | 人员 | 职责 |
|------|-----|----------------|
| 仓库所有者 / 维护者 | Moslem Haghighian | 合并策略、发布打标、SECURITY 联系人、Actions secrets、分支/规则设置 |
| 共同作者 | [Arian Gharedaghi](https://github.com/ariangh001) | 参考模型与实践指南共同作者（见 [CITATION.cff](../../CITATION.cff)） |
| 贡献者 | 社区（通过 PR） | 按照 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [DCO.md](DCO.md) 提交内容修正与改进 |
| 读者 | 公众 | 阅读与使用文档；无写入权限 |

系统参与者与操作详见 [DESIGN.md](DESIGN.md)。

## 版本控制

- **主版本（x.0）：** 首个稳定版本或结构性重大修订（例如 v1.0.0 生命周期模型定版）。
- **次版本（0.x）：** 内容更新、映射修正、附录 E 改进。
- **当前版本：** v2.0.0 —— 包含 Markdown 源文件、机器可读模式与 `in-toto`/DSSE 信封（`schemas/`）、OPA/Conftest 与 Witness 策略（`policies/`）、零依赖静态 MCP/模型扫描器、受控基准测试与 QA 工具（`scripts/` + `tests/`）、标准一致性对照表（`references/`）及文档站点；以及通过 CI 或 `scripts/build-docx.py` 生成的可选 DOCX/PDF。

版本信息记录于 [README.zh.md](../../README.zh.md)、[CHANGELOG.md](CHANGELOG.md) 和 [RELEASE_NOTES.md](RELEASE_NOTES.md)。发布流程见 [RELEASING.md](RELEASING.md)。完整性校验见 [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md)。

## 决策流程

1. 重大结构性变更：尽可能在 GitHub Discussion 或 Issue 中发起，并留出 14 天的意见征求期。
2. 技术修正：提交 Pull Request，并附上章节引用与出处说明。
3. **本仓库**中的安全问题：参见 [SECURITY.md](SECURITY.md) —— 并非读者部署环境中的模型漏洞。
4. 提权权限（管理员、机密信息）：仅在仓库所有者评审协作者的实际需求与信任度后授予。

## 评审期望

贡献内容应包含：

- 为事实性陈述提供一手来源或框架参考依据
- 在适用处按小节提供 **`References / Source mapping`**（参见[第 15 章可追溯性约定](../../chapters-zh/15-conclusion-appendix.md#可追溯性与来源映射规范)）
- 与第 2 章版本说明保持一致的 OWASP/MITRE ID
- 在外部标准之外引入可选的组织级评分或分级辅助机制时，明确界定适用范围边界
- 每次提交均须附带 DCO 签署（[DCO.md](DCO.md)）

同行评审通过 GitHub Pull Request 公开进行；本项目不声称拥有正式的第三方认证。
