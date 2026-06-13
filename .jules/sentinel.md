## 2024-06-13 - [Error Handling Denial of Service (DoS)]
**Vulnerability:** The standard `logging.error()` function does not accept a `file` keyword argument, causing the application to crash with a `TypeError` when triggered within exception handlers.
**Learning:** Using `logging.error(message, file=sys.stderr)` will crash the application. This behaves as a Denial of Service (DoS) vulnerability, particularly when exception handling routines fail themselves.
**Prevention:** Always use standard `logging.error(message)` or `print(message, file=sys.stderr)` instead of combining them improperly.
