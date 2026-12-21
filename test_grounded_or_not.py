import unittest
from pathlib import Path

from grounded_or_not import check_answer


EXAMPLES = Path(__file__).parent / "examples"


class ExampleCasesTest(unittest.TestCase):
    def test_supported_and_unsupported_examples(self):
        reference = (EXAMPLES / "policy.txt").read_text(encoding="utf-8")
        supported = (EXAMPLES / "supported.txt").read_text(encoding="utf-8")
        unsupported = (EXAMPLES / "unsupported.txt").read_text(encoding="utf-8")
        self.assertEqual(check_answer(reference, supported)[0].label, "supported")
        self.assertEqual(check_answer(reference, unsupported)[0].label, "unsupported")

    def test_in_between_example(self):
        reference = (EXAMPLES / "policy.txt").read_text(encoding="utf-8")
        answer = (EXAMPLES / "in_between.txt").read_text(encoding="utf-8")
        self.assertEqual(check_answer(reference, answer)[0].label, "in-between")


if __name__ == "__main__":
    unittest.main()
