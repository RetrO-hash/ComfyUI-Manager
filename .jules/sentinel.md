## 2024-05-24 - [CRITICAL] Fix path traversal in model download API
**Vulnerability:** Path traversal in model download API `get_model_dir` via missing Windows-specific checks. The function only checked for `'/'` and `'..'` but did not check for `\\` or `:`.
**Learning:** `os.path.join` on Windows handles drive letters and backslashes differently. E.g., `os.path.join('/models/etc', 'C:\\some\\path')` yields `C:\\some\\path`.
**Prevention:** Explicitly check for backslashes `\\` and drive letters `:` when validating path components that will be passed to `os.path.join`, especially on Windows.
