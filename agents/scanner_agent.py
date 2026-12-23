def scan_code(code: str):
    issues = []

    if "if a = b" in code:
        issues.append("Possible assignment instead of comparison")

    for line in code.split("\n"):
        if line.strip().startswith("def") and not line.strip().endswith(":"):
            issues.append("Missing ':' in function definition")

    return issues
