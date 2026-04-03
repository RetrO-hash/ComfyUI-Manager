## 2024-05-18 - Path Traversal bypass using drive letters on Windows via os.path.join
**Vulnerability:** A path traversal vulnerability existed in `get_safe_snapshot_path` where `os.path.join` was used to resolve a path. Although checks for `/`, `\`, and `..` were in place, an attacker could supply a target like `D:target` on Windows.
**Learning:** Python's `os.path.join` explicitly resolves drive letters on Windows (e.g. `C:foo.json`). This behavior can bypass standard unix-like validation checks and write/read outside of the intended directory if not properly sanitized.
**Prevention:** Always check for `:` when validating user-supplied path inputs that will be evaluated with `os.path.join` on Windows platforms, or sanitize filenames properly to not include drive letter syntax.
