## 2024-06-19 - [SSRF Mitigation in Install Functions]
**Vulnerability:** The `unzip_install` and `copy_install` functions in `glob/manager_server.py` did not validate the URL schemes for downloaded files, leaving the application vulnerable to Server-Side Request Forgery (SSRF) if an attacker provided a file with a `file://` or other unexpected protocol.
**Learning:** Functions that accept URLs and use `urllib.request.urlopen` must validate that the URL scheme is strictly `http` or `https`.
**Prevention:** Implement an exact string match checking that `urllib.parse.urlparse(url).scheme` is either 'http' or 'https' and abort the operation if the check fails.
