## 2024-05-29 - [logging.error keyword arguments]
**Vulnerability:** Application crashes due to TypeError from invalid arguments to `logging.error()`.
**Learning:** `logging.error()` does not accept a `file` keyword argument (unlike `print()`). Passing `file=sys.stderr` will raise a TypeError: Logger._log() got an unexpected keyword argument 'file'.
**Prevention:** Remove `file=` arguments from `logging.error()` calls as it already natively logs to stderr.

## 2024-05-29 - [SSRF via urllib.request]
**Vulnerability:** Server-Side Request Forgery (SSRF) and Local File Read via `urllib.request.urlopen()`.
**Learning:** `urllib.request` automatically handles various schemes including `file://`. When users can provide URLs for downloading models/extensions, they can provide `file:///etc/passwd` to read local files or make internal network requests.
**Prevention:** Strictly validate that user-provided URLs start with `http://` or `https://` before passing them to `urllib.request.urlopen()` or `requests.get()`.
