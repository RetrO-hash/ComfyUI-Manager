## 2024-05-24 - SSRF via urllib.request and logging crash

**Vulnerability:** `urllib.request.urlopen` in `glob/manager_server.py` and `glob/manager_downloader.py` did not validate URL schemes, allowing local file inclusion and SSRF (e.g. `file://`, `ftp://`). Additionally, standard `logging.error(..., file=sys.stderr)` caused runtime crashes because standard `logging` functions do not accept a `file` kwarg.
**Learning:** Functions accepting URLs from external sources to download models/extensions directly pass input to `urllib.request`. Also, print and logging usage needs validation since mixing `print(..., file=...)` conventions with `logging.error` crashes the service.
**Prevention:** Always parse and explicitly whitelist schemes (like `['http', 'https']`) before making outbound requests using `urllib`. Do not pass `file=` keyword argument to `logging.error`.
