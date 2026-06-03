## 2024-06-03 - SSRF Vulnerability in File Downloads
**Vulnerability:** Server-Side Request Forgery (SSRF) could occur when downloading extensions or models from user-supplied URLs because there was no validation of the URL scheme, allowing dangerous schemes like `file://` to be used.
**Learning:** File, model, and extension downloads must enforce strict URL scheme validation to restrict schemes only to HTTP and HTTPS, preventing local file reads.
**Prevention:** Implement strict URL scheme validation on user-supplied URLs prior to downloading by parsing the URL and ensuring the scheme is either `http` or `https`. Avoid blacklisting specific IP ranges to not break valid local networking downloads.
