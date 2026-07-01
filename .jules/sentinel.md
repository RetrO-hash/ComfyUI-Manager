## 2024-05-24 - SSRF via urllib.request.urlopen
**Vulnerability:** Server-Side Request Forgery (SSRF) and Local File Read due to `urllib.request.urlopen` accepting `file://` schemes from user-supplied URLs.
**Learning:** Unlike `requests.get`, `urllib.request.urlopen` actively supports `file://` schemes. Natively it allows attackers to read local files if the URL scheme is not validated.
**Prevention:** Always implement strict scheme validation (e.g., allowing only http/https) using `urllib.parse.urlparse` when processing user-supplied URLs with `urllib.request`.
