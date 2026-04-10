## 2024-04-10 - Strict URL Scheme Validation in manager_downloader.py
**Vulnerability:** Arbitrary file read and potential SSRF vulnerabilities were present in `glob/manager_downloader.py` download functions (`basic_download_url`, `download_url`, `download_url_with_agent`) as they did not check the URL scheme, allowing `file://` and other unexpected protocols to be processed by libraries like `urllib.request` and `requests`.
**Learning:** Defensive URL handling requires strictly validating the URL scheme against an allowlist of expected protocols (`http` and `https`) *before* passing the URL to any download or request library.
**Prevention:** Apply `urlparse(url).scheme in ['http', 'https']` checks to all user-supplied URLs intended for network requests or downloads.
