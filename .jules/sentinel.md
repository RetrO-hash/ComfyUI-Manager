
## 2024-05-28 - Windows Path Traversal Bypass in os.path.join
**Vulnerability:** Path traversal vulnerability in `get_model_dir` via Windows-style absolute paths.
**Learning:** Standard Unix-style forward slash (`/`) and `..` checks are insufficient on Windows. `os.path.join(base, user_input)` can be bypassed if `user_input` is an absolute path like `C:\` or `\`, overriding the base path entirely.
**Prevention:** Always validate user-supplied paths for Windows specific vectors (`\`, `:`) in addition to `/` and `..` when constructing file paths to avoid cross-platform path traversal vulnerabilities.
