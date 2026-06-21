## 2024-06-21 - SSRF via urllib.request
**Vulnerability:** The `unzip_install` in `glob/manager_server.py` and `download_url_with_agent` in `glob/manager_downloader.py` functions use `urllib.request.urlopen` with user-supplied URLs without strictly validating the URL scheme, allowing Server-Side Request Forgery (SSRF) and Local File Inclusion (LFI) via the `file://` scheme.
**Learning:** `urllib.request.urlopen` natively supports schemes like `file://` and `ftp://`. If the URL source isn't explicitly validated, an attacker can read arbitrary files from the server.
**Prevention:** Always validate URL schemes using `urlparse(url).scheme in ['http', 'https']` before passing user-controlled URLs to any HTTP client library (`urllib`, `requests`, `aiohttp`, etc.).
