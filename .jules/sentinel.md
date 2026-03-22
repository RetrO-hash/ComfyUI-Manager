## 2024-05-20 - Path Traversal in Model Download
**Vulnerability:** Windows-specific path traversal vectors (e.g., backslashes `\` and drive letters `:`) are not explicitly blocked in user-supplied path validation (`save_path`) during model installation, allowing standard Unix-style forward slash `/` checks to be bypassed via `os.path.join`.
**Learning:** Standard Unix-style forward slash `/` checks (`..` or `startswith('/')`) are insufficient on Windows platforms where `\` and `C:` can act as directory separators or absolute paths, respectively. `os.path.join` natively supports these as valid path roots.
**Prevention:** Explicitly block `\` and `:` characters in user-provided file paths or use rigorous cross-platform path resolution techniques before joining with the base directory.
