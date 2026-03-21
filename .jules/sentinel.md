## 2024-05-20 - [Initial entry]
**Vulnerability:** N/A
**Learning:** Initializing sentinel journal.
**Prevention:** N/A
## 2024-05-20 - [Path Traversal bypass on Windows]
**Vulnerability:** Path traversal validations in `get_model_dir` and `resolve_custom_node` (within `glob/manager_server.py`) only checked against Unix-style absolute paths (e.g., `startswith('/')` or `startswith(os.path.sep)`), which allowed absolute paths using backslashes `\` to bypass these checks on Windows and write outside the intended directories (e.g., `\etc\passwd` or `\Windows\System32`).
**Learning:** Checking for standard Unix-style forward slash `/` and `os.path.sep` isn't enough to prevent absolute path traversal. We must explicitly handle Windows-specific path traversal vectors like backslashes `\` or drive letters `:`.
**Prevention:** Always check for `\`, `/` and `:` when validating that paths supplied by users are relative and securely confined within the allowed directories, as `os.path.join` on Windows can treat `\xyz` as absolute and wipe out previous path components.
