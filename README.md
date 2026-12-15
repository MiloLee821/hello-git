# hello-git

Git 与 GitHub 上手练习仓库，用于验证本地 Git 与远程仓库的完整协作流程。

## 环境

- Git 2.55.0（Windows）
- 远程托管：GitHub
- 默认分支：`main`

## 已完成的操作

1. 配置全局身份 `user.name` / `user.email`
2. 从远程克隆仓库到本地
3. 修改文件并提交到本地仓库
4. 推送到 GitHub

## 常用命令速查

```bash
git status              # 查看工作区状态
git add .               # 添加改动到暂存区
git commit -m "说明"    # 提交到本地仓库
git push                # 推送到远程
git pull                # 拉取远程更新
git log --oneline       # 查看提交历史
```

## 目录说明

| 文件 | 说明 |
| --- | --- |
| `README.md` | 项目说明（当前文件） |
| `LICENSE` | MIT 开源协议 |
| `.gitignore` | 忽略规则 |
| `hello.py` | 验证提交用的示例脚本 |

## License

MIT