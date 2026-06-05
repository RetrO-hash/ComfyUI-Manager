## 2024-06-05 - Prevent Server-Side Request Forgery (SSRF) via unchecked URL schemes
**Vulnerability:** File extraction and downloading functions (`unzip_install`, `basic_download_url`, `download_url_with_agent`) using `urllib.request` and `requests` lacked scheme validation, potentially allowing SSRF attacks using `file://` or other restricted schemes.
**Learning:** Functions that download files from user-supplied URLs must explicitly validate and restrict schemes (to `http`/`https`) because underlying libraries do not natively block dangerous local schemes.
**Prevention:** Implement strict URL scheme validation (`parsed.scheme in ['http', 'https']`) using `urllib.parse.urlparse` prior to executing any external requests.
