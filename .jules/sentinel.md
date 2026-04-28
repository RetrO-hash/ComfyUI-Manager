## 2024-04-28 - Prevent SSRF via URL Scheme Validation
**Vulnerability:** File and model download functions lacked URL scheme validation, allowing potential SSRF or local file access using schemes like file://.
**Learning:** Using libraries like `urllib.request` or `requests` without restricting allowed schemes can lead to unintended access to local resources.
**Prevention:** Always validate user-provided URLs to strictly allow only 'http' and 'https' schemes before making requests.
