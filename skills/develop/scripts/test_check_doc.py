"""Run: python -m unittest test_check_doc (from this folder)."""

import unittest

from check_doc import check


class CheckDocTest(unittest.TestCase):
    def test_reports_placeholders_with_line_numbers(self):
        text = "---\nauthor: {username}\n---\n\nSửa [path/to/file]\n<!-- ghi chú -->\n[Điền mô tả]\n"
        errors = check("tasks.md", text)
        self.assertEqual(len(errors), 4)
        self.assertIn("tasks.md:2: placeholder {username}", errors[0])
        self.assertIn("tasks.md:5:", errors[1])

    def test_ignores_code_and_real_content(self):
        text = "Dùng `{spec_dir}` và `[feature]/`.\n\n```ts\nconst a = { b: 1 };\n```\nThư mục [feature]/ theo layer.\n"
        self.assertEqual(check("structure.md", text), [])

    def test_overview_must_stay_under_100_lines(self):
        self.assertEqual(check("docs/overview.md", "a\n" * 99), [])
        self.assertIn("100 lines", check("docs/overview.md", "a\n" * 100)[0])
        self.assertEqual(check("product.md", "a\n" * 150), [])


if __name__ == "__main__":
    unittest.main()
