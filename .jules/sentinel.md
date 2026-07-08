## 2024-05-23 - SSRF via urllib.request.urlopen
**Vulnerability:** User-controlled URLs passed to `urllib.request.urlopen` without scheme validation can lead to Server-Side Request Forgery (SSRF) and local file read via `file://` scheme.
**Learning:** `requests.get` natively blocks `file://`, but `urllib.request.urlopen` does not.
**Prevention:** Strictly validate the URL scheme using `urllib.parse.urlparse` to ensure it is `http` or `https` before passing it to `urllib.request.urlopen`.
