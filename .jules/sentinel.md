## 2024-05-24 - SSRF vulnerability in download routines
**Vulnerability:** The `manager_downloader.py` lacks URL scheme validation in its download functions, allowing SSRF and local file reads (e.g. `file://`, `ftp://`).
**Learning:** Functions that download files via `urllib.request` or `requests` must validate that the URL scheme is strictly `http` or `https` to prevent SSRF vulnerabilities.
**Prevention:** Always validate user-provided URLs by parsing the scheme and ensuring it is safe before making any HTTP requests or handing them off to download managers like `aria2`.
