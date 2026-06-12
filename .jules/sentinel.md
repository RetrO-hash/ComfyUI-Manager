## 2024-06-12 - Fix Python logging bug
**Vulnerability:** Python `logging.error()` called with `file=sys.stderr` crashes the application (TypeError: Logger._log() got an unexpected keyword argument).
**Learning:** `logging` methods don`t accept the `file` keyword argument unlike `print()`. When trying to output to standard error with logging, it causes runtime exceptions.
**Prevention:** Use standard `logging.error("message")` or `print("message", file=sys.stderr)` instead.
