# Contributing

Principles:

1. **Real usability over feature lists.** A channel is only listed as
   working with real-link measurements (success rate, latency, body
   completeness) from a stated egress. Label verified / partial /
   unavailable honestly.
2. **Free, anonymous, read-only, low-dependency.** No login cookies, no
   paid APIs, no captcha bypassing, no heavy browser stacks. Anonymous
   guest identifiers handed to unsigned-in browsers are acceptable if
   labelled as such.
3. **Stdlib first.** Skills are single-file Python (standard library).
   New dependencies need a strong justification.
4. **Fail honestly.** Never present a title/snippet as the body; list
   missing fields; name the actual channel and failure reason.
5. **Security.** Validate URLs, guard SSRF on generic fetches, fence
   untrusted body text against prompt injection, cap response sizes,
   rate-limit requests.

Before submitting: run the offline tests
(`python3 -m unittest discover -s tests -v`) and, for channel changes,
the relevant online self-test with results in the PR description.
