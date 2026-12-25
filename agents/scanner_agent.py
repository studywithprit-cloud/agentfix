"""Find conservative, line-specific repairs without running the supplied code."""
import ast
import re

HEADER = re.compile(r"^([ \t]*(?:async +)?def +[A-Za-z_]\w*\([^#\n]*\))([ \t]*(?:#.*)?)$")
CONDITION = re.compile(r"^([ \t]*if +[A-Za-z_]\w* *)=( *[A-Za-z_]\w* *:.*)$")


def repairs(code):
    lines = code.splitlines(keepends=True)
    issues = []
    for _ in range(min(len(lines), 100)):
        try:
            ast.parse("".join(lines))
            break
        except SyntaxError as error:
            if not error.lineno or error.lineno > len(lines):
                break
            i = error.lineno - 1
        line = lines[i].rstrip("\r\n")
        ending = lines[i][len(line):]
        if HEADER.fullmatch(line):
            line = HEADER.sub(r"\1:\2", line)
            reason = "Missing ':' in function definition"
        elif CONDITION.fullmatch(line):
            line = CONDITION.sub(r"\1==\2", line)
            reason = "Possible assignment instead of comparison"
        else:
            break
        issues.append(f"Line {i+1}: {reason}")
        lines[i] = line + ending
    return issues, "".join(lines)


def scan_code(code):
    return repairs(code)[0]
