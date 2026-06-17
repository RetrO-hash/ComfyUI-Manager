
## 2024-05-24 - SSRF and DoS vulnerabilities in file downloads
**Vulnerability:** The `unzip_install`, `download_url_with_agent` and `download_url` functions accepted URLs without validating their scheme, permitting Server-Side Request Forgery (SSRF) attacks via `file://` or other schemes. Furthermore, several `logging.error()` calls were incorrectly passed `file=sys.stderr`, causing a `TypeError` and potentially crashing the application (DoS).
**Learning:** External URL downloads must explicitly validate URL schemes before processing. Passing `file=` to `logging.error()` is an invalid keyword argument and will crash Python, which turns benign error logging into a Denial of Service vulnerability.
**Prevention:** Always validate URL schemes (e.g., `urlparse(url).scheme in ['http', 'https']`) when fetching data from user-provided URLs. Use `print(message, file=sys.stderr)` instead of `logging.error(..., file=sys.stderr)` or omit the `file` argument completely for `logging` methods.
