## 2026-07-04 - SSRF via urllib.request.urlopen
**Vulnerability:** urllib.request.urlopen natively supports file:// schemes, which allows Server-Side Request Forgery (SSRF) and local file reads when processing user-supplied URLs.
**Learning:** Using urllib.request instead of requests.get exposes the application to SSRF natively without strict scheme validation.
**Prevention:** Implement strict scheme validation using urllib.parse.urlparse to ensure only http and https are allowed before calling urlopen.
