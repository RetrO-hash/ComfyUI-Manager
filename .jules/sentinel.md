
## 2024-05-18 - SSRF Vulnerability in File Downloads
**Vulnerability:** Server-Side Request Forgery (SSRF) allowed passing URLs with local schemes (e.g., `file://`) to `urllib.request` and `requests` in multiple download and install handlers (`unzip_install`, `copy_install`, `download_url`, etc.).
**Learning:** Python URL fetching libraries do not validate schemes by default and can be abused to access local files if user-supplied URLs are not strictly checked.
**Prevention:** Always validate the URL scheme (allow-listing `http` and `https`) using `urllib.parse.urlparse` before passing user-controlled URLs to any HTTP fetching libraries.
