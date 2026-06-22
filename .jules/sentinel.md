## 2024-06-22 - Prevent SSRF via URL Scheme Validation
**Vulnerability:** Server-Side Request Forgery (SSRF) / Arbitrary File Read. The `download_url_with_agent` and `unzip_install` functions accepted arbitrary URLs and passed them directly to `urllib.request.urlopen()`, which natively supports `file://` schemes. This allows malicious extensions or models to read local system files (e.g., `file:///etc/passwd`).
**Learning:** `urllib.request` handles multiple protocols beyond HTTP. When fetching user-provided or external URLs, explicit scheme validation is mandatory to restrict the fetcher to intended protocols.
**Prevention:** Always parse untrusted URLs using `urllib.parse.urlparse` and strictly enforce that `parsed.scheme` is `http` or `https` before passing the URL to fetching libraries.

## 2024-06-22 - Prevent DoS in Error Handlers via Invalid Logging Calls
**Vulnerability:** Application Crash / Denial of Service (DoS) in error handlers. Multiple error handling paths used `logging.error(message, file=sys.stderr)`. The standard Python `logging` module methods do not accept a `file` keyword argument. Triggering an error condition would cause a `TypeError`, converting a handled error into an unhandled application crash.
**Learning:** Developers sometimes confuse `print(..., file=sys.stderr)` with `logging.error(...)`. Such mistakes in error paths are often untested and can act as accidental DoS vectors when unexpected conditions occur.
**Prevention:** Use `print(message, file=sys.stderr)` for direct stderr output, or use standard `logging.error(message)` without the `file` argument. Ensure error-handling paths are tested or validated for basic syntax correctness.
