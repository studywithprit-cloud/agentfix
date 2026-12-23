from agents.scanner_agent import scan_code
from agents.fixer_agent import fix_code
from agents.validator_agent import validate

buggy_code = """
def check(a, b)
    if a = b:
        print("Equal")
"""

issues = scan_code(buggy_code)
print("Scanner Output:", issues)

fixed = fix_code(buggy_code, issues)
print("\nFixed Code:\n", fixed)

result = validate(fixed)
print("\nValidator Feedback:", result)
