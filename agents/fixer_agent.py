from .scanner_agent import repairs


def fix_code(code: str, issues: list):
    detected, result = repairs(code)
    return result if detected == issues else code
