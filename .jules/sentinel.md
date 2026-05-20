## 2024-05-20 - Prevent SSRF via Strict Scheme Validation
**Vulnerability:** Server-Side Request Forgery (SSRF) and local file access via file:// schemes in download utilities (`download_url`, `unzip_install`, `copy_install`).
**Learning:** Utilities relying on `urllib.request` or `requests` must strictly validate the URL scheme because by default, they may allow dangerous schemes like `file://`, potentially exposing local files or services.
**Prevention:** Implement strict allowlisting of URL schemes (only `http` and `https`) using `urllib.parse.urlparse` before performing any download or network request.
