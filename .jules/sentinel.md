## 2024-05-24 - [CRITICAL] Fix SSRF via file:// scheme in urllib.request
**Vulnerability:** `urllib.request.urlopen` allows reading local files via `file://` schemes, which can lead to Server-Side Request Forgery (SSRF) when processing user-supplied URLs for downloads.
**Learning:** While `requests.get` natively blocks `file://` schemes, standard library functions like `urllib.request.urlopen` do not. Without scheme validation, users could read arbitrary local files.
**Prevention:** Always perform strict URL scheme validation (e.g., `urlparse(url).scheme in ['http', 'https']`) when using `urllib.request` with user-supplied URLs to prevent unauthorized local file access.
