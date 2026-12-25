# AgentFix

Follow a short Python example through a scanner, a rule-based fixer and a compilation check.

**Python · Static analysis**

## How it works

`main.py` supplies an intentionally broken snippet. The scanner identifies patterns, the fixer applies targeted changes, and the validator asks Python to compile the result.

## Run locally

Use Python 3. The scanner, fixer and validator rely on the standard library.

```powershell
python main.py
```


## Checks and limits

Run python -m unittest discover -v. The scanner asks the Python parser for the first failing line, then tries a missing function colon or a mistaken assignment between simple names in an if statement. It stops at an unfamiliar error or after 100 attempts. Review the suggested edits before use. Compilation checks syntax only and never runs the snippet.
