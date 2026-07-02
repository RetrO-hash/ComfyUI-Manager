## 2024-07-02 - SSRF vulnerability in urllib.request downloads
**Vulnerability:** Server-Side Request Forgery (SSRF) and Local File Read via `file://` and other schemes in `urllib.request.urlopen()`.
**Learning:** Unlike `requests.get()`, `urllib.request.urlopen()` natively supports the `file://` scheme, allowing local file reads if user-supplied URLs are not strictly validated.
**Prevention:** Always enforce strict scheme validation (e.g., `urlparse(url).scheme in ['http', 'https']`) when using `urllib.request` to process user-supplied URLs.
