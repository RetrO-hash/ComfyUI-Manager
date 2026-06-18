## 2024-06-18 - SSRF Vulnerability in Download Functions
**Vulnerability:** Server-Side Request Forgery (SSRF) was possible via unvalidated URL schemes (e.g., `file://`) in download and install functions (`unzip_install`, `copy_install`, `basic_download_url`, `download_url`, `download_url_with_agent`) within `manager_downloader.py` and `manager_server.py`.
**Learning:** `urllib.request.urlopen` and `requests.get` natively follow local file paths or other dangerous schemes if provided by user input without validation.
**Prevention:** Always validate user-supplied URLs to restrict schemes to `http` and `https` using `urllib.parse.urlparse` before passing them to HTTP client libraries.
