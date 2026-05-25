## 2024-05-25 - Prevent SSRF in download URLs
**Vulnerability:** The application fetches ZIP files and Python scripts from user-supplied URLs without strictly validating the URL scheme, leaving it vulnerable to Server-Side Request Forgery (SSRF) and file access via `file://` schemes.
**Learning:** Functions handling external downloads, such as `urllib.request.urlopen` and `requests.get`, natively resolve dangerous schemes like `file://` if the provided URL scheme is unrestricted, turning external fetch implementations into local file read primitives.
**Prevention:** Always validate and restrict the scheme of user-provided URLs to safe, expected protocols (e.g., `http` and `https`) prior to passing them to download functions.
