## 2024-05-31 - URL Scheme Validation to Prevent SSRF in Installers/Downloaders
**Vulnerability:** Server-Side Request Forgery (SSRF) and local file access vectors via unchecked URL schemes (e.g., `file://`) in downloader/installer functions (`unzip_install`, `copy_install`, `download_url`, `download_url_with_agent`).
**Learning:** URL parameters fetched and processed by `urllib.request` or `requests` must have their schemes strictly validated to prevent attackers from providing arbitrary schemes to read local files or bypass perimeter controls.
**Prevention:** Always parse untrusted URLs using `urllib.parse.urlparse` and ensure the scheme is explicitly within an allowlist (e.g., `['http', 'https']`) before initiating a network request or file read.
