## 2024-05-03 - SSRF via urllib and Windows Path Traversal Bypass
**Vulnerability:** User-provided URLs were processed without scheme validation, allowing SSRF via `file://` to read local files. User-provided file paths were validated using `startswith('/')`, missing Windows-specific paths like `\` and `:`.
**Learning:** Functions like `urllib.request.urlopen` support the `file://` scheme by default, which can lead to severe SSRF if URL inputs are not sanitized. OS-specific path behaviors (like Windows drive letters) bypass simple Unix-style path validation.
**Prevention:** Always parse URLs and strictly allowlist expected schemes (`http`, `https`). Use comprehensive path validation that accounts for Windows-specific directory traversal vectors (`\`, `:`).
