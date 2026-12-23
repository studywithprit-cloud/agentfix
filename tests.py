test_cases = [
    "def f(x)\n print(x)",              # missing :
    "if a = b:\n print(a)",              # assignment instead of comparison
    "def add(a,b):\nreturn a+b",         # indentation error
]
