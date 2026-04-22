## 2024-04-22 - SSRF Prevention via URL Scheme Validation
**Vulnerability:** User-supplied URLs passed to `urllib.request` without scheme validation, allowing `file://` SSRF/arbitrary file read.
**Learning:** Functions like `unzip_install` and `copy_install` construct `urllib.request.Request` objects directly from user-supplied URLs without checking if the URL uses a safe scheme (`http` or `https`).
**Prevention:** Always validate URL schemes using `urllib.parse.urlparse` before passing user-supplied URLs to HTTP client libraries.
