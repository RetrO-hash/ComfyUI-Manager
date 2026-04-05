
## 2024-05-18 - SSRF Vulnerability in Download Functions
**Vulnerability:** The application was using `urllib.request` and `requests` to download models without validating the URL scheme, which could allow Server-Side Request Forgery (SSRF) and unauthorized access to local files via schemes like `file://`.
**Learning:** Even when the expected input is an HTTP/HTTPS URL, user-supplied URLs must be strictly validated before being passed to HTTP clients, as clients might interpret local schemes like `file://` or custom protocols differently and potentially leak local files.
**Prevention:** Always parse and explicitly whitelist allowed schemes (e.g. `['http', 'https']`) on user-provided URLs before fetching them with HTTP clients like `requests` or `urllib`.
