## 2024-05-28 - SSRF Vulnerability in Download Functions
**Vulnerability:** Server-Side Request Forgery (SSRF) allowed via local schema bypass. User input fetching models and extensions permitted schemes such as `file://`, potentially leaking sensitive local files via the application.
**Learning:** URL schemes were not validated before making network requests in `manager_downloader.py` and `manager_server.py`.
**Prevention:** Always validate URL schemes (e.g., restrict to `http` and `https`) using a safe parser like `urllib.parse.urlparse` before executing requests to user-supplied endpoints.
