def validate(code: str):
    try:
        compile(code, "<string>", "exec")
        return "✅ Validation passed: Code is syntactically correct."
    except SyntaxError as e:
        return f"❌ Validation failed: {e}"
