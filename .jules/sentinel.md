## 2024-05-24 - Unrestricted URL Scheme in urllib.request
**Vulnerability:** `urllib.request.urlopen` allows fetching `file://` schemes, leading to SSRF and arbitrary local file read if user controls the URL.
**Learning:** While `requests` inherently blocks `file://`, `urllib.request` does not natively prevent it, requiring strict validation of the URL scheme before usage.
**Prevention:** Always validate URL schemes (e.g., using `urlparse`) to ensure only `http` or `https` are permitted before passing them to `urllib.request.urlopen`.
