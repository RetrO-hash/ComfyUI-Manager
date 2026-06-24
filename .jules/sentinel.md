## 2024-06-24 - SSRF vulnerability via urllib.request.urlopen
**Vulnerability:** Server-Side Request Forgery (SSRF) when handling user-provided URLs in `urllib.request.urlopen` because it natively supports `file://` schemes.
**Learning:** Python's `requests.get` natively blocks `file://` schemes, but `urllib.request.urlopen` actively supports it. Attempting to use `urllib.request` with unsanitized URLs enables arbitrary local file read.
**Prevention:** Always parse URLs (e.g. `urllib.parse.urlparse`) and enforce strict scheme validation (e.g., `scheme in ['http', 'https']`) before passing user-supplied URLs to `urllib.request`.
