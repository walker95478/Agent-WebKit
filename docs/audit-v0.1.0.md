# Open-source audit — v0.1.0 (2026-12-15)

## License / redistribution

- `skills/muse-xkit/`: upstream Jonnyhlkw/muse-xkit, MIT. License text
  and copyright preserved verbatim in that directory; upstream credited
  in README/NOTICE. Redistribution permitted under MIT.
- `skills/muse-cnkit/`: original work, MIT. Design references
  (agent-wechat-reader MIT, all-in-obs MIT, xhs-reader CC BY-NC 4.0)
  contributed no vendored code; field mappings reimplemented.
- Collection docs/installer/tests: MIT. No third-party code relicensed.

## Sensitive-data scan

Scanned all files for personal identifiers, account names, emails,
absolute home paths, tokens/API keys, cookies, caches: clean
(only the public repo URL `github.com/walker95478/Agent-WebKit`).
Test data (`docs/cnkit-test-data.json`) contains metrics, public links
and titles only; body previews were stripped before publication.
No cache, guest-cookie state, or credentials are included.

## Security review

- cnkit: SSRF guard on generic web reads (private/loopback/credential
  URLs refused), response size caps, sequential rate limiting,
  untrusted-body fencing (prompt injection), argv-array subprocess for
  the optional douyin-dl only.
- xkit: public channels by default; optional helper commands
  (Grok/Weir/syndication/SearXNG/RSSHub/Tor via curl) are
  user-configured via environment variables, argv arrays, no shell.
- Neither skill logs in, stores personal cookies, or bypasses captchas
  or login walls. Anonymous guest identifiers are documented in
  SECURITY.md.

## Known limitations (honest labels)

Xiaohongshu/Zhihu script channels are blocked from overseas unsigned-in
egress (measured 0/8 each); Zhihu has a verified host live-browser
fallback. Bilibili subtitles, Weibo keyword search and Toutiao comments
are login-walled/signed. See README capability matrix.
