## 2024-05-24 - Restrict URL downloads to prevent SSRF
**Vulnerability:** The application was allowing arbitrary URL schemes (like `file://`) to be downloaded, posing a risk of Local File Inclusion and Server-Side Request Forgery.
**Learning:** Python's standard `urllib` and `requests` follow the schemes provided, so explicit scheme validation (restricting to `http`/`https`) is necessary before fetching from external, user-provided URLs.
**Prevention:** Validate URL schemes explicitly against an allowlist before using download libraries.
