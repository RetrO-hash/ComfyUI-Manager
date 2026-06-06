## 2026-06-06 - SSRF Vulnerability in Download Functions
**Vulnerability:** The application was vulnerable to Server-Side Request Forgery (SSRF) because `unzip_install` in `glob/manager_server.py` and `download_url_with_agent` in `glob/manager_downloader.py` accept user-supplied URLs without validating the scheme, allowing schemes like `file://` to be passed to `urllib.request.urlopen`.
**Learning:** External URLs provided via API endpoints or configurations must be strictly validated before being used by underlying standard library HTTP client functions to avoid unintended interactions or reading arbitrary local files.
**Prevention:** Always validate that URLs use allowed schemes (e.g. `http` or `https`) via `urllib.parse.urlparse` before initiating requests.
