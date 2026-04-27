## 2024-05-15 - Prevent SSRF in Installation Methods
**Vulnerability:** Several download functions (`unzip_install`, `copy_install`, `basic_download_url`, `download_url_with_agent`) lacked explicit URL scheme validation, creating a potential Server-Side Request Forgery (SSRF) risk when downloading files using `urllib` or `requests`.
**Learning:** Functions that accept URLs to download files directly using low-level libraries should explicitly validate schemes to avoid dangerous protocols like `file://`.
**Prevention:** Use `urllib.parse.urlparse` to explicitly check that the scheme is `http` or `https` before proceeding with the download.
