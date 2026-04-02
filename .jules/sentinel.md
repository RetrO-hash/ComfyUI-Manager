## 2026-04-02 - Path Traversal Vulnerability via OS-specific separators
**Vulnerability:** The `get_model_dir` and `resolve_custom_node` functions only checked for `os.path.sep` or `/` to prevent path traversal, which could be bypassed on Windows using backslashes (`\`) or drive letters (`:`).
**Learning:** Relying purely on `os.path.sep` or simple `/` checks for path traversal protection is insufficient for cross-platform apps since attackers can supply paths matching an alternate OS standard that Python's `os.path` functions may still resolve maliciously.
**Prevention:** Always check explicitly for both forward slashes (`/`) and backslashes (`\`), as well as drive letters (`:`), when validating user-supplied path components, regardless of the host OS.
