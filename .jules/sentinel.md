## 2024-07-07 - SSRF via urllib.request.urlopen
**Vulnerability:** Server-Side Request Forgery (SSRF) and Local File Read via `urllib.request.urlopen` processing user-supplied URLs.
**Learning:** `urllib.request.urlopen` actively supports `file://` schemes by default, unlike `requests.get` which natively blocks them. This can lead to arbitrary local file read if strict scheme validation is not applied.
**Prevention:** Always enforce strict scheme validation (e.g., `urlparse(url).scheme in ['http', 'https']`) when using `urllib.request.urlopen` to handle external URLs.
