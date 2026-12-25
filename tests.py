import unittest
from agents.scanner_agent import scan_code
from agents.fixer_agent import fix_code


class RepairTests(unittest.TestCase):
    def test_multiple_lines(self):
        text = "def same(left, right) # compare\n    if left = right:\n        return True\n"
        result = fix_code(text, scan_code(text))
        self.assertEqual(result, text.replace(") #", "): #").replace(" = ", " == "))
        compile(result, "<test>", "exec")

    def test_preserves_valid_code_and_strings(self):
        for text in ["default = 1", "def read(): return 'if a = b'", "if x == y:\n pass", "# if a = b"]:
            self.assertEqual(scan_code(text), [])
            self.assertEqual(fix_code(text, []), text)

    def test_stops_at_unknown_error(self):
        text = "def f(x):\nreturn x"
        self.assertEqual(fix_code(text, scan_code(text)), text)

    def test_preserves_newlines(self):
        self.assertEqual(fix_code("def f()\r\n pass",scan_code("def f()\r\n pass")), "def f():\r\n pass")
