## 2024-05-18 - Prevent Server-Side Request Forgery (SSRF) in urllib.request downloads
**Vulnerability:** `unzip_install` in `glob/manager_server.py` and `download_url_with_agent` in `glob/manager_downloader.py` download files from user-supplied URLs using `urllib.request.urlopen` without validating the scheme, allowing SSRF attacks using schemas like `file://`.
**Learning:** `urllib.request` natively supports `file://` schemas, which can lead to local file exposure or unintended actions if user URLs are not sanitized to only allow standard web schemes like `http` and `https`.
**Prevention:** Always parse and validate user-supplied URLs to restrict the permitted schemas (e.g., to only `http` and `https`) before passing them to request libraries like `urllib.request` or `requests`.
