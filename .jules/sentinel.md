## 2024-06-15 - Logging Error Denial of Service (DoS)
**Vulnerability:** Calls to `logging.error(..., file=sys.stderr)` inside exception handling blocks crash the application with a `TypeError` because `logging.error` does not accept a `file` keyword argument.
**Learning:** In Python, passing `file=` to `logging.error` throws an exception. When this happens inside a `try...except` block intended to catch and log errors gracefully, it inadvertently causes the application to crash instead, leading to a potential Denial of Service (DoS).
**Prevention:** Ensure `logging.error` is called without the `file` keyword argument, or use `print(..., file=sys.stderr)` if the goal is to explicitly print to standard error without using the logging framework.
