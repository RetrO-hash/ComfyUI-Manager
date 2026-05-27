## 2024-05-27 - Server-Side Request Forgery (SSRF) in Downloads
**Vulnerability:** The application was downloading models and extensions via user-supplied URLs using `urllib.request` and `requests` without checking the URL scheme. An attacker could provide a `file://` URL, leading to local file disclosure or execution through arbitrary local file reads.
**Learning:** External or user-provided URLs in python's `requests` or `urllib.request` allow file schema bypassing if not strictly validated against an allowed-list.
**Prevention:** Strictly enforce `http` and `https` schemes in all URL downloads using `urllib.parse.urlparse`.
