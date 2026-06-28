## 2024-07-04 - SSRF via urllib.request.urlopen
**Vulnerability:** Server-Side Request Forgery (SSRF) allowed reading local files via `file://` schemes because `urllib.request.urlopen` does not block them natively.
**Learning:** Unlike `requests.get`, `urllib.request.urlopen` actively supports `file://` schemes. Strict scheme validation is critically required whenever using `urllib.request` to process user-supplied URLs.
**Prevention:** Implement strict scheme validation using `urllib.parse.urlparse` to only allow `http` and `https` schemes before passing user-supplied URLs to `urllib.request.urlopen`.
## 2024-07-04 - DoS via logging.error with file=sys.stderr
**Vulnerability:** Denial of Service (DoS) vulnerability triggered by passing `file=sys.stderr` to `logging.error()`, which raises a `TypeError` and crashes the application during error handling.
**Learning:** Standard Python `logging.error()` does not accept a `file` keyword argument. Passing it causes a crash, which is especially dangerous in exception handlers as it breaks the error handling flow.
**Prevention:** Use standard `logging.error(message)` or `print(message, file=sys.stderr)` to log errors. Never pass the `file` argument to `logging` functions.
