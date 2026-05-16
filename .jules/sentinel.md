## 2024-05-30 - Create Sentinel Journal\n**Vulnerability:** First entry\n**Learning:** How to journal\n**Prevention:** Be a good sentinel

## 2024-05-30 - Fix SSRF via `urllib.request.urlopen`
**Vulnerability:** Server-Side Request Forgery (SSRF) allowed reading local files and arbitrary schemes because `urllib.request.urlopen` was used without validating that the URL scheme is `http` or `https`.
**Learning:** `urllib.request.urlopen` blindly follows URI schemes like `file://` or `ftp://`. If a user can control the URL downloaded by functions like `unzip_install` or `download_url_with_agent`, they could trigger local file reads or access internal network services.
**Prevention:** Always parse user-provided URLs using `urllib.parse.urlparse` and strictly enforce that the scheme is `http` or `https` before passing the URL to `urllib.request.urlopen`.
