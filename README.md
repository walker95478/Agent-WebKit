# Agent-WebKit

[![CI (offline)](https://github.com/walker95478/Agent-WebKit/actions/workflows/ci.yml/badge.svg)](https://github.com/walker95478/Agent-WebKit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/walker95478/Agent-WebKit)](https://github.com/walker95478/Agent-WebKit/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

面向 AI Agent 的轻量级开源互联网内容读取 Skill 集合。支持国内外社交媒体
及内容平台，优先**免费、匿名、只读、低依赖**，并特别关注**海外部署环境**
下的实际可用性——所有能力标注都来自真实链接实测，不夸大。

[English README](README_EN.md)

## 解决什么问题

用户把一条分享链接丢给 Agent，Agent 应该能自己读到真实正文并分析，
而不是对着标题和搜索摘要猜。现实是：很多平台对未登录/海外出口有风控，
现成工具要么要登录 Cookie、要么要付费 API、要么依赖一整套浏览器自动化。
Agent-WebKit 的做法是每个平台找一条**公开、免登录**的读取通道，
主通道失败落备用通道；读不到就如实报失败原因，绝不拿摘要冒充正文。

## 包含的 Skill

| Skill | 平台 | 能力 |
|---|---|---|
| [muse-xkit](skills/muse-xkit/) | X / Twitter | 读帖、评论、账号时间线、关键词搜索、通道健康检查 |
| [muse-cnkit](skills/muse-cnkit/) | 微信公众号、B站、微博、今日头条、抖音、小红书、知乎 | 读正文/图片/互动数据、评论（B站/微博）、搜索（B站/微博热搜）、doctor/capabilities |

两个 Skill 独立、可单独安装使用，均为 Python 标准库零依赖单文件脚本。

## 平台能力矩阵（2026-12-15 海外出口、未登录实测）

✅ 实测通过 · ⚠️ 部分可用 · ❌ 当前不可用（如实报告）

| 平台 | 读正文 | 评论 | 搜索 | 说明 |
|---|---|---|---|---|
| X / Twitter | ✅ | ✅ 分页 | ✅ | FxEmbed 主通道，Nitter 等回退 |
| 微信公众号 | ✅ 8/8 | ❌ | ❌ | 全文+图片；海外限速约 24s/篇；图文帖（小绿书）已支持 |
| B站 | ✅ 6/6 | ⚠️ 约3条热门 | ✅ | 信息/简介/互动；字幕为登录墙不可得 |
| 微博 | ✅ 6/6 | ✅ 约20条 | ⚠️ 仅热搜 | 自动匿名访客 Cookie（非登录） |
| 今日头条 | ✅ 7/7 | ❌ | ❌ | 全文约 1.6s；评论接口需签名 |
| 抖音 | ✅ | ❌ | ❌ | 委托可选依赖 douyin-dl（见 cnkit INSTALL） |
| 小红书 | ❌ 0/8 | ❌ | ❌ | 海外未登录被平台 300031 挡；解析器就绪，出口变化即通 |
| 知乎 | ❌ 脚本 0/8 | ❌ | ❌ | 脚本 403；宿主有活浏览器时可读全文（备用通道） |
| 微信视频号 | ❌ | ❌ | ❌ | 无成熟免登录通道，未实现 |

理论兼容但未验证：国内/住宅出口下小红书、知乎脚本通道（解析器已实现）；
Windows/macOS 运行（纯标准库，预期兼容，CI 覆盖 Linux 为主）。

## 快速开始

```bash
git clone https://github.com/walker95478/Agent-WebKit.git
cd Agent-WebKit

# 安装全部 Skill 到你的 Agent skills 目录（不覆盖已有同名目录）
python3 scripts/install.py install --all --target ~/.agent/skills
# 或只装一个
python3 scripts/install.py install muse-cnkit --target ~/.agent/skills
# 查看安装状态 / 更新指定 Skill
python3 scripts/install.py status --target ~/.agent/skills
python3 scripts/install.py update muse-cnkit --target ~/.agent/skills
```

不安装也能直接跑：

```bash
python3 skills/muse-xkit/scripts/xkit.py read https://x.com/jack/status/20
python3 skills/muse-cnkit/scripts/cnkit.py read "https://mp.weixin.qq.com/s/xxxx"
python3 skills/muse-cnkit/scripts/cnkit.py capabilities
```

<details>
<summary>真实输出预览：<code>cnkit.py capabilities</code>（2026-12-15 海外出口实测）</summary>

```text
微信公众号 (wechat): read=full (8/8, ~24s/篇海外限速) | comments=no | search=no
小红书 (xhs): read=blocked overseas unsigned-in (0/8, error 300031); parser ready
哔哩哔哩 (bilibili): read=full (info/desc/stats; subtitles login-walled) | comments=partial (~3 hot) | search=yes
微博 (weibo): read=full (anonymous visitor cookie) | comments=yes (~20) | search=hot list only
今日头条 (toutiao): read=full (7/7, ~1.6s) | comments=no (signed API) | search=no
抖音 (douyin): read=full metadata via douyin-dl | comments=no | search=no
知乎 (zhihu): read=script blocked (403 overseas); live-browser fallback verified
```

</details>

<details>
<summary>真实输出预览：<code>cnkit.py read</code> 返回结构（正文截断示意）</summary>

```text
platform: wechat
status: full
title: <文章标题>
author: <公众号名>
published: 2026-12-14
images: 16
<<<CNKIT_BODY_BEGIN>>>
<正文纯文本，围栏内一律按不可信外部内容处理，防提示注入>
<<<CNKIT_BODY_END>>>
```

</details>

## 不同 Agent 的适配

Skill 形态是通用的：`SKILL.md`（frontmatter 含 name/description 路由说明）
+ `scripts/` 单文件 CLI。支持 skills 目录的 Agent（Muse 等）把
`skills/<name>/` 整个目录放进 skills 目录即可；其他 Agent 把 SKILL.md
内容作为工具说明注入、按其中命令调用脚本即可。知乎备用通道需要宿主
具备活浏览器能力，详见 [cnkit INSTALL](skills/muse-cnkit/INSTALL.md)。

## 已知限制与故障排查

- 微信单篇约 24s 是海外限速，属正常，不要重复发起；高频可能触发验证页。
- 小红书/知乎在海外未登录出口读不到是平台限制，不是安装问题；
  先跑 `cnkit.py doctor` 看通道探针，再看 `capabilities` 的标注。
- B站字幕、微博关键词搜索、头条评论均为登录墙/签名接口，免登录不可得。
- 抖音需要可选依赖 douyin-dl，未装时其余平台不受影响。
- 通道会随平台改版失效：每个 Skill 都有 doctor/status 自检，
  失败输出会写明实际通道与原因。

## 隐私、安全与合规

- 不登录任何平台账号、不使用个人 Cookie、不付费、不绕验证码/登录墙。
  B站 buvid、微博访客 Cookie 是平台发给未登录浏览器的匿名标识，
  自动申请、本地缓存，不是登录。
- 只读公开内容；顺序请求、限速；正文输出带不可信内容围栏，防提示词注入。
- 通用网页读取有 SSRF 防护（拒绝私网/回环/带凭据 URL）。
- 请遵守各平台服务条款与当地法律；本项目仅供学习与个人 Agent 使用，
  不得用于批量抓取、绕过付费墙或侵犯他人权益。详见 [SECURITY.md](SECURITY.md)。

## 第三方致谢

- [Jonnyhlkw/muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)（MIT）：
  muse-xkit 的上游，许可证保留在 `skills/muse-xkit/LICENSE`。
- FxEmbed、Nitter 公开实例：xkit 的公开读取通道。
- [lyf9528/douyin-dl](https://github.com/lyf9528/douyin-dl)：抖音可选依赖。
- Githun1314/agent-wechat-reader（MIT）、hztBUAA/all-in-obs（MIT）、
  Jiaranbb/xhs-reader（CC BY-NC 4.0）：cnkit 设计参考（未 vendor 代码，
  字段映射为自写实现）。完整审计见 [docs/](docs/)。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。原则：真实可用性优先于功能清单；
新通道必须带真实链接实测结果；不引入登录/付费/重依赖。

## 许可证

集合本身 MIT（见 [LICENSE](LICENSE)）；各 Skill 目录内的 LICENSE 优先，
第三方代码按其原许可证，见 [NOTICE](NOTICE)。
