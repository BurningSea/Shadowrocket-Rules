# Shadowrocket-Rules

基于 [Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) 的 Shadowrocket 配置文件（每日更新，支持广告过滤），并融合 [proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules) 中的 **Futu（富途）/ Moomoo** 规则，确保使用本配置时富途与 Moomoo 相关交易、行情域名均稳定走 `PROXY`。

## 上游规则来源

1. **基础与广告过滤规则**：[Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)（`release` 分支，每日构建）
2. **富途 / Moomoo 规则**：[proxyBug/tigertrade-moomoo-rules](https://github.com/proxyBug/tigertrade-moomoo-rules)（`main` 分支 `rule/Shadowrocket/Moomoo.list`）

## 使用方法

- **方法一（推荐，扫码一键添加）**：使用 iOS 系统相机 / Safari 或 Shadowrocket 内置扫码功能，扫描下方任意配置对应的二维码即可直接导入。
- **方法二（手动粘贴）**：在 Shadowrocket 中进入 **配置 → 右上角 `+`**，粘贴对应规则地址并点击「下载」。
- 导入或更新规则后，建议断开并重新连接一次 Shadowrocket 以确保新规则生效。

## 规则索引

| 规则名称 | 代理范围 | 直连范围 | 广告过滤 |
| :--- | :--- | :--- | :---: |
| [白名单过滤 + 广告（推荐）](#白名单过滤--广告) | 其他国外网站 + **富途/Moomoo** | 国内网站、top500 可直连网站 | 是 |
| [黑名单过滤 + 广告](#黑名单过滤--广告) | GFWList + **富途/Moomoo** | 其余网站 | 是 |
| [懒人配置](#懒人配置) | 国外常用服务 + **富途/Moomoo** | 国内常用服务 | 是 |
| [懒人配置（含策略组）](#懒人配置含策略组) | 按策略组分流 + **富途/Moomoo** | 国内常用服务 | 是 |
| [白名单过滤](#白名单过滤) | 其他国外网站 + **富途/Moomoo** | 国内网站、top500 可直连网站 | 否 |
| [黑名单过滤](#黑名单过滤) | GFWList + **富途/Moomoo** | 其余网站 | 否 |
| [国内外划分 + 广告](#国内外划分--广告) | 国外网站 + **富途/Moomoo** | 国内 IP | 是 |
| [国内外划分](#国内外划分) | 国外网站 + **富途/Moomoo** | 国内 IP | 否 |
| [代理去广告](#代理去广告) | 除局域网外全部（含 **富途/Moomoo**） | 局域网 | 是 |
| [直连去广告](#直连去广告) | 仅 **富途/Moomoo** | 其余全部 | 是 |
| [回国规则 + 广告](#回国规则--广告) | 中国网站 + **富途/Moomoo** | 国外网站 | 是 |
| [回国规则](#回国规则) | 中国网站 + **富途/Moomoo** | 国外网站 | 否 |
| [去广告基础配置](#去广告基础配置) | **富途/Moomoo** | 其余全部 | 是 |
| [仅去广告规则模块](#仅去广告规则模块) | 仅 `[Rule]` 规则（含 **富途/Moomoo**） | — | 是 |

---

## 白名单过滤 + 广告

白名单中包含可直连的网站与中国网站，其余网站及富途/Moomoo 默认走代理，包含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_whitelist_ad.conf`

<img src="figure/sr_top500_whitelist_ad.png" width="200" alt="sr_top500_whitelist_ad 二维码" />

## 黑名单过滤 + 广告

黑名单中包含 GFWList 与富途/Moomoo 规则走代理，其余网站默认直连，包含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_banlist_ad.conf`

<img src="figure/sr_top500_banlist_ad.png" width="200" alt="sr_top500_banlist_ad 二维码" />

## 懒人配置

开箱即用的懒人分流配置，国内外常用 App 单独分流，并强制富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/lazy.conf`

<img src="figure/lazy.png" width="200" alt="lazy 二维码" />

## 懒人配置（含策略组）

含代理分组的懒人配置，下载后可在 `ⓘ → 代理分组` 中灵活调整各流媒体/应用策略，富途/Moomoo 强制走 `PROXY`。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/lazy_group.conf`

<img src="figure/lazy_group.png" width="200" alt="lazy_group 二维码" />

## 白名单过滤

白名单规则，不含广告过滤，富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_whitelist.conf`

<img src="figure/sr_top500_whitelist.png" width="200" alt="sr_top500_whitelist 二维码" />

## 黑名单过滤

黑名单规则，不含广告过滤，富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_top500_banlist.conf`

<img src="figure/sr_top500_banlist.png" width="200" alt="sr_top500_banlist 二维码" />

## 国内外划分 + 广告

国内 IP 直连，国外网站与富途/Moomoo 走代理，包含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_cnip_ad.conf`

<img src="figure/sr_cnip_ad.png" width="200" alt="sr_cnip_ad 二维码" />

## 国内外划分

国内 IP 直连，国外网站与富途/Moomoo 走代理，不含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_cnip.conf`

<img src="figure/sr_cnip.png" width="200" alt="sr_cnip 二维码" />

## 代理去广告

局域网直连，其余所有请求（含富途/Moomoo）走代理，包含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_proxy_banad.conf`

<img src="figure/sr_proxy_banad.png" width="200" alt="sr_proxy_banad 二维码" />

## 直连去广告

全局直连去广告，富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_direct_banad.conf`

<img src="figure/sr_direct_banad.png" width="200" alt="sr_direct_banad 二维码" />

## 回国规则 + 广告

海外回国配置，中国网站与富途/Moomoo 走代理，国外网站直连，包含广告过滤。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_backcn_ad.conf`

<img src="figure/sr_backcn_ad.png" width="200" alt="sr_backcn_ad 二维码" />

## 回国规则

海外回国配置，不含广告过滤，富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_backcn.conf`

<img src="figure/sr_backcn.png" width="200" alt="sr_backcn 二维码" />

## 去广告基础配置

纯去广告基础配置，并确保富途/Moomoo 走代理。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_adb.conf`

<img src="figure/sr_adb.png" width="200" alt="sr_adb 二维码" />

## 仅去广告规则模块

仅包含 `[Rule]` 区块（去广告 + 富途/Moomoo 代理规则），适合与其他配置联用。

规则地址：`https://raw.githubusercontent.com/BurningSea/Shadowrocket-Rules/main/sr_ad_only.conf`

<img src="figure/sr_ad_only.png" width="200" alt="sr_ad_only 二维码" />

---

## 规则合并与自动更新说明

- Futu / Moomoo 的 `PROXY` 规则会被自动注入到每份配置 `[Rule]` 区块的**最顶部**（位于 `DOMAIN-SUFFIX,cn,DIRECT`、`China.list,DIRECT` 和 `GEOIP,CN,DIRECT` 之前），避免 `futu.cn` 或国内解析 IP 被直连规则优先命中。
- 原始 `Moomoo.list` 同步保存在 `rules/Moomoo.list`，便于追踪上游变更。
- 上游 `Johnshall/Shadowrocket-ADBlock-Rules-Forever` 每日北京时间 08:00 左右重新构建规则；本仓库通过 GitHub Actions（[`.github/workflows/sync-rules.yml`](.github/workflows/sync-rules.yml)）**每天 UTC 02:00（北京时间 10:00）** 自动拉取两个上游仓库的最新规则并执行合并与校验，仅在规则实际变动时自动提交并推送。
- 也支持在 GitHub 仓库的 **Actions → Sync Shadowrocket Rules → Run workflow** 中随时手动触发同步。
