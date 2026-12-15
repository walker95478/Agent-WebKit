# muse-cnkit

Free, login-free reader for Chinese content platforms, built for Muse /
AI agents. Standard-library Python, one file, no API keys, no accounts.

```bash
python3 scripts/cnkit.py read "<url-or-share-text>" [--json]
python3 scripts/cnkit.py comments "<url>" [--count 20]
python3 scripts/cnkit.py search "<keyword>" --platform bilibili|weibo
python3 scripts/cnkit.py doctor
python3 scripts/cnkit.py capabilities
```

Platforms: WeChat Official Account articles, Bilibili (info/comments/search),
Weibo (post/comments/hot list, anonymous visitor cookie), Toutiao articles,
Douyin metadata (delegates to the existing `douyin-dl` tool if installed),
Xiaohongshu and Zhihu parsers (currently walled for unsigned-in overseas
egress — failures are reported honestly, never faked), generic web fallback.

Design notes, measured success rates and channel facts: see `SKILL.md`.
Construction report and raw test data: see the collection repo `docs/`. Install/migration: see `INSTALL.md`.

Upstream inspiration / field mappings (no code vendored):
- Githun1314/agent-wechat-reader (MIT) — WeChat safety checks & parsing shape
- Jiaranbb/xhs-reader (CC BY-NC 4.0) — Xiaohongshu field mapping (reimplemented)
- hztBUAA/all-in-obs (MIT) — short-link resolution chain
