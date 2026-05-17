## 2026-05-17 - SSRF via urllib and Logging Crash

**Vulnerability:** Server-Side Request Forgery (SSRF) was possible because user-supplied URLs were passed to `urllib.request.urlopen` and `requests.get` without scheme validation, allowing local file reading via `file://`. Additionally, `logging.error` calls contained `file=sys.stderr`, causing application crashes when triggered.
**Learning:** `urllib.request.urlopen` naturally supports `file://` scheme, leading to trivial local file exposure if URLs are uncontrolled. Moreover, standard library `logging.error()` does not accept a `file=` parameter (unlike `print`), resulting in a `TypeError` and subsequent application crash during exception handling.
**Prevention:** Explicitly validate URL schemes against an allowlist (`http`, `https`) before fetching. Remove `file=sys.stderr` from `logging.error()` calls or replace with `print` if stderr specific routing is required.
