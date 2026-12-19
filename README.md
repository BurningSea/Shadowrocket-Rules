# Shadowrocket-Rules

基于 [Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) 的 Shadowrocket 配置文件（每日更新，支持广告过滤），并融合 [proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules) 中的 **Futu（富途）/ Moomoo** 规则，确保使用本配置时富途与 Moomoo 相关交易、行情域名均稳定走 `PROXY`。

## 上游规则来源

1. **基础与广告过滤规则**：[Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)（`release` 分支，每日构建）
2. **富途 / Moomoo 规则**：[proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules)（`main` 分支 `rule/Shadowrocket/Moomoo.list`）

## Shadowrocket 配置订阅链接

在 Shadowrocket 中进入 **配置 → 添加配置**，粘贴以下任意一个 Raw 链接即可使用：

### 常用推荐

| 配置文件 | 说明 | Raw 订阅链接 |
| :--- | :--- | :--- |
| `sr_top500_whitelist_ad.conf` | **白名单 + 去广告**（推荐：国内直连、国外与富途/Moomoo 走代理，含广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_whitelist_ad.conf` |
| `sr_top500_banlist_ad.conf` | **黑名单 + 去广告**（GFWList 与富途/Moomoo 走代理，其余直连，含广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_banlist_ad.conf` |
| `lazy.conf` | **懒人配置**（官方懒人配置风格 + 富途/Moomoo 走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/lazy.conf` |
| `lazy_group.conf` | **懒人配置（含策略组）**（带分应用策略组 + 富途/Moomoo 走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/lazy_group.conf` |

### 全部配置列表

| 配置文件 | 说明 | Raw 订阅链接 |
| :--- | :--- | :--- |
| `sr_top500_whitelist.conf` | 白名单（无广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_whitelist.conf` |
| `sr_top500_banlist.conf` | 黑名单（无广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_banlist.conf` |
| `sr_cnip_ad.conf` | CNIP 分流 + 去广告 | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_cnip_ad.conf` |
| `sr_cnip.conf` | CNIP 分流（无广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_cnip.conf` |
| `sr_backcn_ad.conf` | 海外回国 + 去广告 | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_backcn_ad.conf` |
| `sr_backcn.conf` | 海外回国（无广告过滤） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_backcn.conf` |
| `sr_proxy_banad.conf` | 全局代理 + 去广告 | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_proxy_banad.conf` |
| `sr_direct_banad.conf` | 全局直连 + 去广告（富途/Moomoo 仍走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_direct_banad.conf` |
| `sr_adb.conf` | 去广告基础配置（富途/Moomoo 走代理） | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_adb.conf` |
| `sr_ad_only.conf` | 仅 `[Rule]` 规则模块 | `https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_ad_only.conf` |

## 规则合并说明

- Futu / Moomoo 的 `PROXY` 规则会被自动注入到每份配置 `[Rule]` 区块的**最顶部**（位于 `DOMAIN-SUFFIX,cn,DIRECT`、`China.list,DIRECT` 和 `GEOIP,CN,DIRECT` 之前），避免 `futu.cn` 或国内解析 IP 被直连规则优先命中。
- 原始 `Moomoo.list` 同步保存在 `rules/Moomoo.list`，便于追踪上游变更。

## 自动更新机制

- 上游 `Johnshall/Shadowrocket-ADBlock-Rules-Forever` 每日北京时间 08:00 左右重新构建规则。
- 本仓库通过 GitHub Actions（[`.github/workflows/sync-rules.yml`](.github/workflows/sync-rules.yml)）**每天 UTC 02:00（北京时间 10:00）** 自动拉取两个上游仓库的最新规则并执行合并与校验。
- 仅在规则内容实际发生变化时自动提交并推送。
- 也支持在 GitHub 仓库的 **Actions → Sync Shadowrocket Rules → Run workflow** 中随时手动触发同步。
