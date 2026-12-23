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

## What to check

Compare the reported issues with the edited source and validation output. Look at `tests.py` for additional example strings.

## Scope and limitations

The rules cover selected patterns only. A successful compile does not establish that the program behaves correctly. The example strings are not an automated test suite.
