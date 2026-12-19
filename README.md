# Shadowrocket-Rules

基于 [skystar2/Shadowrocket-Rules](https://github.com/skystar2/Shadowrocket-Rules) 的 Shadowrocket 配置文件，并融合 [proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules) 中的 **Futu（富途）/ Moomoo** 规则，确保使用本配置时富途与 Moomoo 相关交易、行情域名均稳定走 `PROXY`。

## 上游规则来源

1. **基础规则**：[skystar2/Shadowrocket-Rules](https://github.com/skystar2/Shadowrocket-Rules)（`master` 分支）
2. **富途 / Moomoo 规则**：[proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules)（`main` 分支 `rule/Shadowrocket/Moomoo.list`）

## Shadowrocket 配置订阅链接

在 Shadowrocket 中进入 **配置 → 添加配置**，粘贴以下任意一个 Raw 链接即可使用：

| 配置文件 | 说明 | Raw 订阅链接 |
| :--- | :--- | :--- |
| `sr_top500_whitelist.conf` | **白名单模式**（推荐：国内与可直连站点直连，其余走代理，富途/Moomoo 强制走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_whitelist.conf` |
| `sr_top500_banlist.conf` | **黑名单模式**（GFWList 与富途/Moomoo 走代理，其余直连） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_banlist.conf` |
| `sr_cnip.conf` | **CNIP 模式**（国内 IP 直连，国外与富途/Moomoo 走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_cnip.conf` |
| `sr_backcn.conf` | **回国模式**（国内站点与富途/Moomoo 走代理，其余直连） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_backcn.conf` |

## 规则合并说明

- Futu / Moomoo 的 `PROXY` 规则会被自动注入到每份配置 `[Rule]` 区块的**最顶部**（位于 `DOMAIN-SUFFIX,cn,DIRECT` 和 `GEOIP,CN,DIRECT` 之前），避免 `futu.cn` 或国内解析 IP 被直连规则优先命中。
- 原始 `Moomoo.list` 同步保存在 `rules/Moomoo.list`，便于追踪上游变更。

## 自动更新机制

- 通过 GitHub Actions（[`.github/workflows/sync-rules.yml`](.github/workflows/sync-rules.yml)）**每天 UTC 02:00（北京时间 10:00）** 自动拉取两个上游仓库的最新规则并执行合并与校验。
- 仅在规则内容实际发生变化时自动提交并推送。
- 也支持在 GitHub 仓库的 **Actions → Sync Shadowrocket Rules → Run workflow** 中随时手动触发同步。
