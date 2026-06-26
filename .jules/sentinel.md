## 2024-06-26 - SSRF Vulnerability via urllib.request.urlopen
**Vulnerability:** Server-Side Request Forgery (SSRF) risk in file download routines (`download_url_with_agent`, `unzip_install`) caused by missing scheme validation. The `urllib.request.urlopen` function allows non-HTTP schemes (like `file://`) to be loaded, enabling local file read if users supply arbitrary URLs.
**Learning:** `requests.get` natively blocks `file://`, but `urllib.request.urlopen` natively supports it. Any user-supplied URL passed to `urllib.request` must have its scheme explicitly validated.
**Prevention:** Always parse URLs (e.g., using `urllib.parse.urlparse`) and enforce a strict allowlist (e.g., `http` and `https`) before downloading files using `urllib.request`.
