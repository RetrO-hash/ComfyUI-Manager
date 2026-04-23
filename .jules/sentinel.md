## 2024-05-15 - Prevent SSRF in Download Functions
**Vulnerability:** Download functions using `urllib.request` and `requests` accepted user-provided URLs without restricting the scheme, allowing potential SSRF or local file inclusion via the `file://` scheme.
**Learning:** `urllib.request.urlopen` processes `file://` URLs out-of-the-box, introducing risks if external URLs aren't validated correctly against a strict whitelist.
**Prevention:** Always validate and restrict the `scheme` property of a parsed URL (using `urlparse`) to `http` and `https` before passing the URL to fetching libraries.
