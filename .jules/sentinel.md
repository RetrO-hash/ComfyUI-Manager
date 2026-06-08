## 2024-06-08 - SSRF in download URLs
**Vulnerability:** Server-Side Request Forgery via `file://` scheme in `basic_download_url` and `download_url_with_agent`.
**Learning:** Always explicitly validate URL schemes for user-provided URLs before fetching to prevent local file reads.
**Prevention:** Ensure strict scheme checking (`http`, `https`) before calling `requests.get` or `urllib.request.urlopen`.
