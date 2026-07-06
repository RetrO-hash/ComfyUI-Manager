## 2024-05-19 - SSRF Vulnerability in Download Functions
**Vulnerability:** The functions `unzip_install` in `glob/manager_server.py` and `download_url_with_agent` in `glob/manager_downloader.py` used `urllib.request.urlopen` with user-supplied URLs without verifying the URL scheme, which allowed arbitrary local file reads via the `file://` scheme.
**Learning:** Always validate and restrict the URL scheme when using `urllib.request.urlopen` or similar functions to fetch data based on user input, as they do not inherently block local file schemes like `requests` does.
**Prevention:** Explicitly validate URL schemes using `urllib.parse.urlparse` and only allow `http` and `https` schemes before performing web requests with `urllib`.
