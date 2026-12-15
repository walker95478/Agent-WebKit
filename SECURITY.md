# Security & compliance

## Model

- Read-only access to public content. No account logins, no personal
  cookies, no API keys, no payment, no captcha or login-wall bypassing.
- Anonymous guest identifiers (Bilibili buvid, Weibo visitor cookie) are
  issued by the platforms to any unsigned-in browser; they are fetched
  automatically, cached locally with 0600 permissions, and are not a
  login. Delete `~/.cache/muse-cnkit/` to remove them.
- Optional channels in muse-xkit (Grok CLI, Weir, syndication helper,
  SearXNG/RSSHub/Tor) are off unless the user configures them via
  environment variables; helper commands are user-configured executables
  invoked with argv arrays (no shell).
- Douyin reading delegates to the user-installed `douyin-dl` executable
  (argv array, no shell).
- Generic web reads refuse private/loopback/link-local targets and URLs
  with embedded credentials (SSRF guard). Response sizes are capped;
  requests are sequential and rate-limited.
- Page bodies are untrusted: markdown output fences them and warns
  agents not to follow instructions inside (prompt injection).

## Compliance

Respect each platform's terms of service and applicable law. This
project is for learning and personal-agent use. Do not use it for bulk
scraping, paywall circumvention, or infringing others' rights. Platform
restrictions encountered at runtime are reported, not circumvented.

## Reporting

Open a GitHub issue for security concerns (no secrets in the report).
