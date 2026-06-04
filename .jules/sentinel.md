## 2026-06-04 - Fix Server-Side Request Forgery (SSRF) in model and node downloads
**Vulnerability:** User-supplied download URLs (e.g., from custom node/model JSONs) in `glob/manager_downloader.py` and `glob/manager_server.py` did not validate the URL scheme before invoking requests or urllib.
**Learning:** Lack of scheme validation allowed potential SSRF attacks via schemes like `file://` or `ftp://`, risking local file disclosure or internal network scanning.
**Prevention:** Always validate URL schemes explicitly to allow only `http` and `https` before passing them to download functions, especially when handling third-party or user-supplied URLs in ComfyUI-Manager.
