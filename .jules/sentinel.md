## 2024-05-24 - Path Traversal bypass via Windows Path Formats
**Vulnerability:** Path validation only checked for `..` and paths starting with `/`, allowing attackers to bypass checks using Windows drive letters (`C:`) or backslashes (`\`) for arbitrary file write.
**Learning:** In Python, standard Unix-style forward slash `/` checks are insufficient for cross-platform path validation, as standard library path functions like `os.path.join` on Windows can still traverse directories if backslashes or drive letters are supplied.
**Prevention:** Explicitly validate against both forward and backslashes, as well as colons (to prevent drive letters), or use robust cross-platform path resolution like `pathlib` with `.resolve()` and `.is_relative_to()`.
