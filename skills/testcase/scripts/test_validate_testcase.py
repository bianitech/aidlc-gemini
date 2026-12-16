"""Run: python -m unittest test_validate_testcase (from this folder; needs openpyxl)."""

import unittest

from validate_testcase import validate

TC = """### [P{p}] TC-LOGIN-{n}: {title}

- **Category:** Login Form > Submit
- **Test Type:** {test_type}
- **Design Method:** ST
- **Requirement:** FR-01
- **Precondition:** None
- **Test Steps:**
  1. Nhập email
  2. Nhấn Đăng nhập
- **Test Data:** {data}
- **Expected Results:**
  1. Email hiển thị trong ô
{expected}- **Notes:**
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
"""


def doc(*cases: str) -> str:
    return "# Test Cases: Demo\n\n## Test Cases\n\n" + "\n".join(cases)


def tc(n="001", p=0, title="Đăng nhập đúng", test_type="Functional", data='email: "a@b.com"',
       expected="  2. Chuyển tới Dashboard\n"):
    return TC.format(n=n, p=p, title=title, test_type=test_type, data=data, expected=expected)


class ValidateTest(unittest.TestCase):
    def test_valid_file_has_no_errors_and_reports_next_id(self):
        errors, info = validate(doc(tc("001"), tc("002", p=1, title="Sai mật khẩu")))
        self.assertEqual(errors, [])
        self.assertIn("Next ID: TC-LOGIN-003", info)

    def test_detects_contract_violations(self):
        errors, _ = validate(doc(
            tc("001", test_type="Smoke", data="{password}", expected=""),
            tc("001"),
        ))
        text = "\n".join(errors)
        self.assertIn("duplicate ID", text)
        self.assertIn("is not one of the 12 types", text)
        self.assertIn("placeholder {password}", text)
        self.assertIn("2 Test Steps but 1 Expected Results", text)

    def test_unparseable_tc_is_reported(self):
        broken = tc("002").replace("- **Design Method:** ST\n", "")
        errors, _ = validate(doc(tc("001"), broken))
        self.assertTrue(any("TC-LOGIN-002: malformed" in e for e in errors))

    def test_single_case_category_is_reported(self):
        errors, _ = validate(doc(tc("001")))
        self.assertTrue(any("has only 1 test case" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
