
## $(date +%Y-%m-%d) - [SSRF vulnerability via urllib]
**Vulnerability:** Found multiple download functions utilizing urllib or requests without strict URL scheme validation, allowing potential SSRF or local file inclusion via file:// and ftp://.
**Learning:** External URLs supplied as parameters in the codebase weren't being adequately checked for correct protocol schemes (http/https). It is critical to enforce safe URL schemes alongside error handling that correctly utilizes python's logging module without attempting to pass the invalid 'file=sys.stderr' argument, which was causing application crashes upon error.
**Prevention:** Use urlparse from urllib.parse to validate the URL scheme is strictly 'http' or 'https' prior to making HTTP requests via urllib.request or requests.
