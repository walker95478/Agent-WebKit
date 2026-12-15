# muse-cnkit 施工报告

日期：2026-12-15（Asia/Shanghai）｜环境：本机海外出口（美国），Python 3.12，
顺序请求间隔 ≥1s，全程未登录、未用个人账号/Cookie、未付费、未绕验证码。
原始数据：`docs/test-data.json`（合并 143 条，已脱敏）+ 分方向数据 /
`data-xhs.json` / `data-p1.json`；分方向报告 `report-wechat.md` /
`report-xhs.md` / `report-p1.md`。

## 结论先行

`muse-cnkit` 已封装并注册为自定义 Skill
（`<skill-dir>/`，单文件标准库零依赖）。
今后 用户 直接发国内平台链接/分享文案，自动路由 cnkit；X 仍走 muse-xkit。

真实可用：**微信公众号、B站、微博、今日头条、抖音** 五个平台免登录读正文。
**小红书、知乎脚本通道被海外未登录出口挡死**（实测 0/8、0/8），如实报失败；
知乎有活浏览器备用通道（实测可读全文），小红书活浏览器同被挡，
稳定读取需 用户 拍板专用小号登录方案（未启用）。

## 候选项目实测与去留

| 项目 | 许可/体量 | 实际形态 | 实测 | 去留 |
|---|---|---|---|---|
| Githun1314/agent-wechat-reader | MIT，10★ | 单文件标准库脚本，域名白名单/验证页检测齐全 | 本体真跑 1 篇成功（24s，正文完整）；同路基线 8/8 | **保留为设计蓝本**，逻辑自研并入 cnkit，未 vendor 代码 |
| sweesama/readgzh | AGPL-3.0，10★，活跃 | 付费托管云服务（匿名 10 积分/天，¥9–39/月），本地跑不起来，内容进共享缓存 | 匿名 API 0/2（60s 超时） | 淘汰（付费/AGPL/超时）；克隆已清理 |
| hermiod99-vibe/Agent-Social-Reader | MIT，7★ | 只有 SKILL.md 片段；微信靠 Camoufox 无头浏览器只取前 5000 字，其余平台靠付费 AgentLens | Jina 回退读微信 0/2（429） | 淘汰；克隆已清理 |
| Jiaranbb/xhs-reader | CC BY-NC 4.0，36★ | 标准库脚本，短链→抓页→noteDetailMap | 本体真跑 1 条：`No noteDetailMap`（与基线 0/8 一致） | 淘汰本体，字段映射自写复刻（NC 许可不 vendor） |
| Panniantong/Agent-Reach | MIT，约12万★，v1.6.2 活跃 | 覆盖 B站/V2EX/GitHub/YouTube 等；**不覆盖微信/知乎/微博/抖音/头条**；小红书唯一后端 OpenCLI 需 Node+Chrome+**登录并复制登录态**，其 changelog 自承小红书未测通 | 需登录按红线未测 | 淘汰（违红线+覆盖错位）；克隆已清理 |
| hztBUAA/all-in-obs | MIT，61★ | Obsidian 插件，只做微信+小红书，附零依赖 Node 脚本，短链解析链最完整 | 同路基线小红书 0/8；只认 xhslink.com 漏 .cn | 保留为参考（短链链思路），cnkit 双认 .com/.cn |

补充评估（未引入）：bilibili-api / bilibili-API-collect 已归档（律师函、无许可）、
MediaCrawler 已归档且必须扫码登录、RSSHub 活跃但过重且 AGPL、微博系列
（dataabc）无许可证、fxzhihu 已失效（域名出售）。自研基线已覆盖所需接口，
引入任何库收益为负。

## 平台功能矩阵（实测口径）

| 平台 | read | comments | search | 主通道 | 备用通道 | 成功率/耗时 |
|---|---|---|---|---|---|---|
| 微信公众号 | ✅全文+图 | ❌ | ❌ | 桌面 UA 直抓 `#js_content` | 微信 WebView UA | 8/8，约24s/篇（海外限速） |
| 小红书 | ❌300031 挡 | ❌ | ❌ | 短链+`__INITIAL_STATE__` 解析器（就绪） | 无（活浏览器同挡） | 0/8，约7s/条 |
| 知乎 | ❌脚本403 | ❌ | ❌ | 页面 js-initialData | **活浏览器**（实测全文） | 脚本0/8；浏览器1/1 |
| 微博 | ✅正文/图/转评赞 | ✅约20条 | ⚠️仅热搜 | ajax + 匿名访客 Cookie | 无 | 正文6/6、评论6/6，约1.6–2s |
| B站 | ✅信息/简介/互动 | ⚠️约3条热门 | ✅ | api view + 匿名 buvid | 页面 `__INITIAL_STATE__` | 6/6，约0.7s；字幕登录墙 |
| 抖音 | ✅元数据/文案 | ❌ | ❌ | 既有 douyin-dl | 无 | 复验成功，约11s |
| 今日头条 | ✅全文+图 | ❌需签名 | ❌ | m.toutiao.com/i{aid}/info/ | 无 | 7/7，约1.6s |
| 微信视频号 | ❌未实现 | ❌ | ❌ | 无成熟免登录通道 | 无 | — |

游客标识：B站 buvid、微博访客 SUB 为平台发给未登录浏览器的匿名标识，
自动申请、缓存于 `~/.cache/muse-cnkit/state.json`（0600），非登录。
其余平台零 Cookie。全部免费，无额度/费用；限制即各平台风控与限速本身。

## cnkit 实现

- 路径：`<skill-dir>/`（SKILL.md / README.md /
  LICENSE / scripts/cnkit.py 约 1100 行，标准库零依赖，无 venv 需求）。
- 命令：`read / comments / search --platform / doctor / capabilities`，
  均支持 `--json`；read 自动提取分享文案链接、识别平台、主备回退、
  24h 缓存、顺序限速、响应大小上限、通用网页 SSRF 防护（拒私网/凭据 URL）。
- 输出：Markdown（正文以 `<<<CNKIT_BODY_BEGIN>>>` 围栏标注不可信内容，
  防提示词注入）或结构化 JSON；status 分 full/partial/failed，
  缺失字段逐项标注，不编造。
- 注册：SKILL.md 写明默认路由（国内链接→cnkit，X→xkit，普通网页→通用工具；
  知乎 failed 时改走活浏览器；小红书如实报 300031）。

## 验收记录（2026-12-15 晚，cnkit 本体）

- capabilities / doctor：全绿（doctor 含 buvid、访客 Cookie、头条接口探针）。
- read：公众号 1 篇 full（24.1s，4840 字 5 图）+ 缓存命中；B站 full
  （0.8s）；头条 full（1.2s，2214 字）；微博 full/partial（正文+互动）；
  抖音分享文案 full（作者/文案/互动）；知乎 failed 如实报 403+浏览器备用；
  小红书分享文案 failed 如实报 300031。
- comments：微博 5 条、B站 3 条热门，均带作者/赞/时间。
- search：B站关键词 3 条真实结果；微博返回热搜榜并标注关键词搜索需登录。
- **muse-xkit 回归**：未改动其任何文件（git status 干净），
  `xkit.py read` 实测读帖成功（FxEmbed 通道，1.1s）。

## 使用示例

```bash
python3 <skill-dir>/scripts/cnkit.py read "https://mp.weixin.qq.com/s/xxxx"
python3 <skill-dir>/scripts/cnkit.py read "复制打开抖音 https://v.douyin.com/xxxx/"
python3 <skill-dir>/scripts/cnkit.py comments "https://weibo.com/1671109627/RvV9B4Bax" --count 5
python3 <skill-dir>/scripts/cnkit.py search "计算机网络" --platform bilibili
python3 <skill-dir>/scripts/cnkit.py doctor
```

## 未解决 / 待 用户 拍板

1. **小红书**：海外未登录被平台统一 300031 挡（脚本与活浏览器皆然）。
   稳定读取只有登录浏览器路线（Agent-Reach/OpenCLI + 专用小号），
   属账号风险决策，未拍板不启用。解析器已就绪，出口变化即通。
2. **知乎**：脚本通道 403，靠活浏览器备用（慢但全文）；无脚本级方案。
3. B站字幕、微博关键词搜索、头条评论/搜索、公众号阅读量/评论：
   均为登录墙或签名接口，免登录不可得，已在输出中标注缺失。
4. 微信海外限速约 24s/篇，高频可能触发验证页；cnkit 串行+缓存+如实失败。
5. 图文（小绿书）、付费/删除文章、微头条/头条视频、长微博全文：
   长微博已接 longtext 接口（样本未触发全文验证），其余未覆盖。
