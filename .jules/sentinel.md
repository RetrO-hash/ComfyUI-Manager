## 2024-05-18 - SSRF vulnerability due to arbitrary schemes in urllib.request
**Vulnerability:** `unzip_install`, `copy_install` and other downloader functions use `urllib.request.urlopen` or `requests.get` with user-provided URLs without validating the URL scheme, which allows SSRF and arbitrary local file reads via the `file://` scheme.
**Learning:** Python's standard `urllib.request` happily fetches `file://` URIs if the scheme isn't explicitly restricted to HTTP/HTTPS.
**Prevention:** Always validate that user-provided URLs use safe schemes (`http` or `https`) before passing them to HTTP client libraries.
