
## $(date +%Y-%m-%d) - Fix Windows Path Traversal Vulnerability in Model Download
**Vulnerability:** The application validated user-supplied download paths to prevent directory traversal by checking `..` and `startswith('/')`. However, it failed to account for Windows-specific path indicators such as backslashes `\` and drive letters `:`. This allowed an attacker to supply a path like `C:\Windows\System32\...` and write files to arbitrary locations on a Windows server.
**Learning:** Path traversal and absolute path validation must be platform-agnostic, especially when running on environments that can be deployed on Windows. Standard Unix `/` root checks are insufficient.
**Prevention:** Always use robust cross-platform path validation, or normalize paths using `os.path.normpath()` and verify they reside within the expected directory tree, or simply check for Windows drive letters and backslashes in addition to forward slashes.
