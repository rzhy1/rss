# GitHub Commit Monitor

监控配置中的公开 GitHub 仓库和分支提交变化，定时生成汇总 Atom/RSS，并为每个仓库/分支生成独立 Atom。

## Targets

配置文件：`config/repos.json`，共 11 个监控目标（10 个仓库、11 个分支）。

## Setup

监控项目位于 `rzhy1/rss` 仓库的 `commit-monitor/` 子目录，不会覆盖原文件或接管现有 Pages。

1. 在 Actions 手动运行 `Monitor GitHub commits` 一次，之后每 10 分钟自动运行。
2. 成功运行后，以下每个链接均可单独订阅。
3. 若 workflow 没有写权限，请在 Settings → Actions → General 中允许写入 repository contents。

## 独立 Atom 订阅（首次运行成功后可用）

- [aria2/aria2 (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/aria2-aria2-master.atom.xml)
- [P3TERX/aria2.conf (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/P3TERX-aria2.conf-master.atom.xml)
- [DustinWin/clash_singbox-tools (main)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/DustinWin-clash_singbox-tools-main.atom.xml)
- [MetaCubeX/subconverter (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/MetaCubeX-subconverter-master.atom.xml)
- [ACL4SSR/ACL4SSR (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/ACL4SSR-ACL4SSR-master.atom.xml)
- [haishanh/yacd (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/haishanh-yacd-master.atom.xml)
- [haishanh/yacd (gh-pages)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/haishanh-yacd-gh-pages.atom.xml)
- [MetaCubeX/Yacd-meta (gh-pages)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/MetaCubeX-Yacd-meta-gh-pages.atom.xml)
- [bulianglin/demo (main)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/bulianglin-demo-main.atom.xml)
- [iwxf/free-v2ray (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/iwxf-free-v2ray-master.atom.xml)
- [rockdaboot/wget2 (master)](https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/rockdaboot-wget2-master.atom.xml)

## 汇总订阅

- Atom: `https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/atom.xml`
- RSS: `https://raw.githubusercontent.com/rzhy1/rss/main/commit-monitor/public/rss.xml`

## Local run

`python scripts/monitor.py`（Python 3.10+）
