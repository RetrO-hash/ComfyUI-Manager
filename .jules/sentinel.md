## 2024-11-20 - [Fix SSRF/Arbitrary File Download in Model Installation]
**Vulnerability:** The function `check_whitelist_for_model` in `glob/manager_server.py` used to whitelist models only checked if the requested `save_path`, `base`, and `filename` matched an entry in the whitelist, but it failed to check if the requested `url` was the same as the whitelisted URL.
**Learning:** This could allow an attacker to bypass the whitelist by requesting a whitelisted file path but providing a malicious external URL, potentially downloading arbitrary files (like malicious `.pth` files) leading to Remote Code Execution (RCE) or Server-Side Request Forgery (SSRF).
**Prevention:** Always validate all security-critical parameters, especially URLs when verifying against a whitelist.
