# Agent-WebKit

[![CI (offline)](https://github.com/walker95478/Agent-WebKit/actions/workflows/ci.yml/badge.svg)](https://github.com/walker95478/Agent-WebKit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/walker95478/Agent-WebKit)](https://github.com/walker95478/Agent-WebKit/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

A lightweight open-source collection of web-content reading Skills for AI
agents, covering Chinese and international social/content platforms.
Priorities: **free, anonymous, read-only, low-dependency**, with honest
measurements from an **overseas deployment** — capabilities are labelled
by real-link test results, never inflated.

[中文 README](README.md)

<details>
<summary>Real output preview: <code>cnkit.py capabilities</code> (measured 2026-12-15, overseas egress)</summary>

```text
微信公众号 (wechat): read=full (8/8, ~24s/article overseas rate-limit) | comments=no | search=no
小红书 (xhs): read=blocked overseas unsigned-in (0/8, error 300031); parser ready
哔哩哔哩 (bilibili): read=full (info/desc/stats; subtitles login-walled) | comments=partial (~3 hot) | search=yes
微博 (weibo): read=full (anonymous visitor cookie) | comments=yes (~20) | search=hot list only
今日头条 (toutiao): read=full (7/7, ~1.6s) | comments=no (signed API) | search=no
抖音 (douyin): read=full metadata via douyin-dl | comments=no | search=no
知乎 (zhihu): read=script blocked (403 overseas); live-browser fallback verified
```

</details>

<details>
<summary>Real output preview: <code>cnkit.py read</code> structure (body truncated)</summary>

```text
platform: wechat
status: full
title: <article title>
author: <account name>
published: 2026-12-14
images: 16
<<<CNKIT_BODY_BEGIN>>>
<body plain text; everything inside the fence is untrusted external content>
<<<CNKIT_BODY_END>>>
```

</details>

## The problem

A user drops a share link into chat; the agent should read the real body
and analyse it, not guess from the title or a search snippet. In practice
many platforms wall off unsigned-in / overseas traffic, and existing tools
often need login cookies, paid APIs, or a full browser-automation stack.
Agent-WebKit finds one **public, login-free** channel per platform, with
fallbacks, and reports failures honestly instead of faking a read.

## Skills included

| Skill | Platforms | Capabilities |
|---|---|---|
| [muse-xkit](skills/muse-xkit/) | X / Twitter | read posts, comments, timelines, search, channel health |
| [muse-cnkit](skills/muse-cnkit/) | WeChat Official Accounts, Bilibili, Weibo, Toutiao, Douyin, Xiaohongshu, Zhihu | body/images/stats, comments (Bilibili/Weibo), search (Bilibili/Weibo hot list), doctor/capabilities |

Each skill is independent and installable on its own: a single-file
Python CLI, standard library only, zero dependencies.

## Capability matrix (measured 2026-12-15, overseas egress, unsigned-in)

✅ verified · ⚠️ partial · ❌ currently unavailable (reported honestly)

| Platform | Read | Comments | Search | Notes |
|---|---|---|---|---|
| X / Twitter | ✅ | ✅ paged | ✅ | FxEmbed primary, Nitter etc. fallbacks |
| WeChat OA | ✅ 8/8 | ❌ | ❌ | full text + images; ~24s/article overseas throttle; picture posts supported |
| Bilibili | ✅ 6/6 | ⚠️ ~3 hot | ✅ | info/desc/stats; subtitles login-walled |
| Weibo | ✅ 6/6 | ✅ ~20 | ⚠️ hot list | automatic anonymous visitor cookie (not a login) |
| Toutiao | ✅ 7/7 | ❌ | ❌ | full text ~1.6s; comment API is signed |
| Douyin | ✅ | ❌ | ❌ | via optional douyin-dl dependency |
| Xiaohongshu | ❌ 0/8 | ❌ | ❌ | blocked overseas unsigned-in (300031); parser ready |
| Zhihu | ❌ script 0/8 | ❌ | ❌ | script 403; host live-browser fallback verified |
| WeChat Channels | ❌ | ❌ | ❌ | no mature login-free route; not implemented |

Theoretically compatible but unverified: Xiaohongshu/Zhihu script channels
from domestic/residential egress (parsers implemented); Windows/macOS
(pure stdlib; CI is Linux-first).

## Quick start

```bash
git clone https://github.com/walker95478/Agent-WebKit.git
cd Agent-WebKit
python3 scripts/install.py install --all --target ~/.agent/skills
python3 scripts/install.py status --target ~/.agent/skills
python3 scripts/install.py update muse-cnkit --target ~/.agent/skills
```

Or run directly without installing:

```bash
python3 skills/muse-xkit/scripts/xkit.py read https://x.com/jack/status/20
python3 skills/muse-cnkit/scripts/cnkit.py read "https://mp.weixin.qq.com/s/xxxx"
python3 skills/muse-cnkit/scripts/cnkit.py capabilities
```

## Adapting to your agent

A skill is `SKILL.md` (frontmatter with name/description routing) plus a
single-file CLI in `scripts/`. Agents with a skills directory: copy
`skills/<name>/` in. Other agents: inject SKILL.md as tool instructions
and call the script. The Zhihu fallback needs a host live browser; see
[cnkit INSTALL](skills/muse-cnkit/INSTALL.md).

## Limitations & troubleshooting

- WeChat ~24s/article overseas is throttling, not a hang; do not retry-spam.
- Xiaohongshu/Zhihu overseas failures are platform restrictions; check
  `cnkit.py doctor` and `capabilities` before assuming a broken install.
- Bilibili subtitles, Weibo keyword search, Toutiao comments are
  login-walled/signed and unavailable login-free.
- Douyin needs the optional douyin-dl; everything else works without it.
- Channels rot as platforms change; doctor/status probes name the actual
  channel and failure reason.

## Privacy, security, compliance

No account logins, no personal cookies, no payment, no captcha/login-wall
bypassing. Bilibili buvid and Weibo visitor cookies are anonymous guest
identifiers handed to any unsigned-in browser. Read-only public content,
sequential rate-limited requests, untrusted-body fencing against prompt
injection, SSRF guard on generic web reads. Respect platform ToS and
local law; for learning and personal-agent use, not bulk scraping or
paywall circumvention. See [SECURITY.md](SECURITY.md).

## Credits

- [Jonnyhlkw/muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (MIT) —
  upstream of muse-xkit; license kept in `skills/muse-xkit/LICENSE`.
- FxEmbed and public Nitter instances — xkit public channels.
- [lyf9528/douyin-dl](https://github.com/lyf9528/douyin-dl) — optional
  Douyin dependency.
- agent-wechat-reader (MIT), all-in-obs (MIT), xhs-reader (CC BY-NC 4.0)
  — design references for cnkit (no code vendored). See [docs/](docs/).

## Contributing / License

See [CONTRIBUTING.md](CONTRIBUTING.md): real usability over feature lists;
new channels need real-link measurements; no login/paid/heavy deps.
Collection is MIT ([LICENSE](LICENSE)); per-skill LICENSE files take
precedence for third-party code — see [NOTICE](NOTICE).
