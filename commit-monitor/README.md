# GitHub Commit Monitor

监控配置中的公开 GitHub 仓库和分支提交变化，定时生成 Atom 与 RSS。

## Targets

见 `config/repos.json`，当前配置了 11 个监控目标（10 个仓库、11 个分支目标）。

## Setup

此监控项目部署在 `rzhy1/rss` 仓库的 `commit-monitor/` 子目录，不会覆盖原项目文件，也不会接管/覆盖现有 GitHub Pages。

1. Actions 页面手动运行 `Monitor GitHub commits` 一次，之后按 10 分钟计划执行。
2. 订阅 Feed（Raw 地址）：
   - Atom: `https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/atom.xml`
   - RSS: `https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/rss.xml`
3. 若 Workflow permissions 默认禁止写入，请在 Settings → Actions → General 中允许 workflow 写入 repository contents。

默认使用 Actions 的 `GITHUB_TOKEN` 访问公开 API；脚本支持 `GH_TOKEN` 环境变量覆盖。脚本采用 ETag 条件请求、间隔、滚动历史和 SHA 去重。API限流或网络失败会记录错误并继续处理其他目标；下一次运行继续补查。

## Local run

`python scripts/monitor.py`

需要 Python 3.10+。
