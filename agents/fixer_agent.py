def fix_code(code: str, issues: list):
    fixed_code = code

    # Fix assignment instead of comparison
    if "assignment instead of comparison" in " ".join(issues):
        fixed_code = fixed_code.replace("if a = b", "if a == b")

    # Fix missing colon in function definition
    if "Missing ':' in function definition" in " ".join(issues):
        lines = fixed_code.split("\n")
        for i, line in enumerate(lines):
            if line.strip().startswith("def") and not line.strip().endswith(":"):
                lines[i] = line + ":"
        fixed_code = "\n".join(lines)

    return fixed_code
