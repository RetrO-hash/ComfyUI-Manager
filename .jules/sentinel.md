## 2025-04-26 - SSRF Vulnerability in Download Functions
**Vulnerability:** `glob/manager_downloader.py` allowed downloading files using arbitrary URL schemes like `file://` in `basic_download_url` and `download_url_with_agent` due to lack of scheme validation.
**Learning:** Functions designed to download remote resources (e.g., extensions, models) using `urllib` or `requests` can perform Server-Side Request Forgery (SSRF) and Local File Inclusion (LFI) if they do not explicitly restrict the allowed URL schemes.
**Prevention:** Always parse user-supplied URLs using `urllib.parse.urlparse` and validate that the scheme is restricted to `http` or `https` before passing the URL to fetching functions.
