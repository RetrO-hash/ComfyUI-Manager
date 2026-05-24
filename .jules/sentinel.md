## 2024-05-24 - SSRF vulnerability in download endpoints
**Vulnerability:** User-supplied URLs passed to `urllib.request.urlopen` in `manager_server.py` and `manager_downloader.py` were not validated, allowing SSRF (Server-Side Request Forgery) attacks such as reading local files using the `file://` scheme.
**Learning:** `urllib.request.urlopen` blindly follows the scheme specified in the URL (including `file://` and `ftp://`), so scheme validation must be explicitly implemented when downloading from user-supplied URLs.
**Prevention:** Always parse untrusted URLs using `urllib.parse.urlparse` and ensure `scheme in ('http', 'https')` before making outward requests.
