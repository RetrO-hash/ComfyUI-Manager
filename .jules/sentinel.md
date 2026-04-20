## 2024-05-24 - SSRF in download and install handlers
**Vulnerability:** File and model download endpoints (`unzip_install`, `copy_install`, `download_url`, etc.) did not explicitly validate the scheme of user-provided URLs. This permitted Server-Side Request Forgery (SSRF) vulnerabilities, specifically allowing the download and possible subsequent execution or exposure of arbitrary local files using the `file://` scheme.
**Learning:** URL-handling libraries like `urllib` and `requests` will resolve and act upon non-HTTP schemes (such as `file://` or `ftp://`) by default.
**Prevention:** Always enforce explicit allowlisting of safe URL schemes (e.g., `http://` and `https://`) whenever user-supplied URLs are used to initiate downloads or outbound requests.

## 2024-05-24 - Application crash due to invalid `logging.error` usage
**Vulnerability:** The application was crashing upon encountering errors because of invalid keyword arguments passed to the standard library `logging.error()` function (i.e. `logging.error(..., file=sys.stderr)`).
**Learning:** `logging.error()` in Python's standard `logging` module does not accept a `file` keyword argument.
**Prevention:** Either rely on the proper configuration of `logging` handlers to redirect error output to `sys.stderr`, or use standard `print(..., file=sys.stderr)` instead of `logging` functions.
