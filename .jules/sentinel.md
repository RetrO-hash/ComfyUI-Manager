## 2024-05-24 - Prevent SSRF in Manager Downloaders
**Vulnerability:** Server-Side Request Forgery (SSRF) was possible via `file://` or other schemes because user-supplied URLs were passed to `urllib.request.urlopen()` and `requests.get()` without strict scheme validation.
**Learning:** `urllib.request.urlopen()` and `requests.get()` can follow unintended schemes if not explicitly restricted, allowing attackers to read local files or scan internal network endpoints.
**Prevention:** Always enforce strict scheme validation (e.g., `http` and `https`) on all user-supplied URLs before attempting a download or network request.
