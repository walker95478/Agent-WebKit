# Changelog

## v0.1.0 — 2026-12-15

First public release of the Agent-WebKit collection.

- muse-xkit: read X posts/comments/timelines and search without an API
  key or account cookies (FxEmbed primary, Nitter/SearXNG/RSSHub
  fallbacks). Upstream: Jonnyhlkw/muse-xkit (MIT).
- muse-cnkit: login-free reading for WeChat Official Accounts (incl.
  picture posts), Bilibili, Weibo, Toutiao and Douyin (via douyin-dl);
  Xiaohongshu/Zhihu parsers included with honest overseas-egress failure
  reporting (Zhihu live-browser fallback documented).
- Installer (`scripts/install.py`): install all/one skill, status, update;
  never overwrites an existing skill without explicit `--force`.
- Offline unit/security tests in CI; online platform tests are
  manually triggered only.
