## 2024-05-30 - logging.error TypeError with file=sys.stderr
**Vulnerability:** Code calls `logging.error(..., file=sys.stderr)` which throws a TypeError in Python because `logging.error` does not accept a `file` keyword argument. This can crash the application during error handling, leading to a Denial of Service.
**Learning:** This pattern was incorrectly copied from `print(..., file=sys.stderr)` to `logging.error`. Error logging methods like `logging.error` output to the configured streams (often stderr by default) without needing the `file` argument.
**Prevention:** Remove `file=sys.stderr` from `logging.error` calls. Check codebase for `grep -rn "file=sys.stderr"` and ensure they are only on `print` statements.
