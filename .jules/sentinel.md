## 2024-05-20 - SSRF and Local File Read Prevention via URL Scheme Validation
**Vulnerability:** Functions handling URL downloads (`unzip_install`, `copy_install`, `download_url_with_agent`) lacked scheme validation, allowing potential Server-Side Request Forgery (SSRF) and Local File Read via `file://` schemes.
**Learning:** Functions that accept user-provided URLs for downloading or fetching data must explicitly validate the URL scheme to prevent access to unintended resources.
**Prevention:** Always parse the URL using `urllib.parse.urlparse` and verify that the scheme is explicitly allowed (e.g., `['http', 'https']`) before making the request.
