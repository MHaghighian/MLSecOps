# 发布完整性（Release Integrity）

官方发布是指在 [MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) 上以 [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases) 形式发布的 **git 标签**。发布产物包括带标签的源码树（+ `SHA256SUMS` 与密码学签名），以及针对新 `v*.*.*` 发布版本通过 `.github/workflows/handbook-artifacts.yml` 由 CI 构建的 DOCX/PDF 文件与 `HANDBOOK-SHA256SUMS.txt`。

## 我们发布的内容

对于每个官方发布版本（由 Create Release 工作流 / [RELEASING.md](RELEASING.md) 生成）：

| 资产 | 用途 |
|-------|---------|
| Git 标签（例如 `v1.5.0`） | 指向发布提交的不可变指针 |
| `SHA256SUMS` | 与发布相关路径的密码学哈希清单（`chapters-en/`、`assets/`、`schemas/`、`policies/`、`references/`、`releases/`、`scripts/`、`tests/`、`.github/` 及根目录文档） |
| `SHA256SUMS.sigstore.json` 或 `.asc` | 对 `SHA256SUMS` 进行的 Cosign 无密钥签名捆绑包（bundle）或维护者 GPG 分离签名 |

## 验证发布版本

1. 打开对应标签的 [GitHub Release](https://github.com/MHaghighian/MLSecOps/releases)，并确认发布者账号。  
2. 从该 Release 下载 `SHA256SUMS` 及签名文件（如已附加）。  
3. 检出标签并验证哈希：

```bash
git fetch --tags
git checkout v1.5.0
python scripts/generate_release_manifest.py --verify SHA256SUMS
```

4. 验证签名（来自 Create Release 工作流的 cosign 无密钥签名捆绑包）：

```bash
cosign verify-blob --bundle SHA256SUMS.sigstore.json SHA256SUMS
```

或者，如果发布了 `.asc` 分离签名，使用 GPG 验证：

```bash
gpg --verify SHA256SUMS.asc SHA256SUMS
```

如果历史发布版本尚未包含 `SHA256SUMS`，请信任 Release 页面上显示的**附注标签（annotated tag）**与提交 SHA；新版本均遵循上述流程。
