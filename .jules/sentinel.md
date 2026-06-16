## 2024-06-16 - SSRF and DoS Vulnerabilities
**Vulnerability:**
1. SSRF: Lack of scheme validation in `download_url_with_agent` (`glob/manager_downloader.py`) and `unzip_install` (`glob/manager_server.py`) allows using arbitrary schemes like `file://` to read local files via the User-Agent download requests.
2. DoS: Invalid `file=sys.stderr` argument passed to `logging.error` crashes the application when an error occurs during component installation or updating (`glob/manager_server.py`).

**Learning:**
1. URLs parsed for downloading content must strictly validate their schemes before making a request, as `urllib.request` supports more schemes than just HTTP.
2. `logging.error` does not accept a `file` keyword argument, causing unhandled `TypeError` crashes.

**Prevention:**
1. Enforce strict scheme checking (`http` or `https`) using `urlparse` before performing a download.
2. To log directly to stderr, use standard `logging.error()` or explicitly print `sys.stderr`, avoiding keyword arguments on standard logging module functions that don't support them.
