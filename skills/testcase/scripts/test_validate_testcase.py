"""Run: python -m unittest test_validate_testcase (from this folder)."""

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


SRS = "| BR-001 | Khóa sau 5 lần |\n| FR-01 | Đăng nhập |\n| FR-02 | Quên mật khẩu |\n| FR-03 | [REMOVED] Bỏ |\n"


class ValidateTest(unittest.TestCase):
    def test_valid_file_has_no_errors_and_reports_next_id(self):
        errors, info = validate([doc(tc("001"), tc("002", p=1, title="Sai mật khẩu"))])
        self.assertEqual(errors, [])
        self.assertIn("Next ID: TC-LOGIN-003", info)

    def test_detects_contract_violations(self):
        errors, _ = validate([doc(
            tc("001", test_type="Smoke", data="{password}", expected=""),
            tc("001"),
        )])
        text = "\n".join(errors)
        self.assertIn("duplicate ID", text)
        self.assertIn("is not one of the 12 types", text)
        self.assertIn("placeholder {password}", text)
        self.assertIn("2 Test Steps but 1 Expected Results", text)

    def test_json_in_inline_code_is_not_a_placeholder(self):
        data = '`{"email": "a@b.com"}`'
        self.assertEqual(validate([doc(tc("001", data=data), tc("002"))])[0], [])

    def test_unparseable_tc_is_reported(self):
        broken = tc("002").replace("- **Design Method:** ST\n", "")
        errors, _ = validate([doc(tc("001"), broken)])
        self.assertTrue(any("TC-LOGIN-002: malformed" in e for e in errors))

    def test_single_case_category_is_reported_only_below_level_1(self):
        errors, _ = validate([doc(tc("001"))])
        self.assertTrue(any("has only 1 test case" in e for e in errors))
        self.assertEqual(validate([doc(tc("001").replace("Login Form > Submit", "Login Form"))])[0], [])

    def test_coverage_against_srs_over_all_files_of_the_feature(self):
        first = doc(tc("001"), tc("002")).replace(
            "## Test Cases", "## Not Covered\n\n| FR-02 | Kiểm ở suite e2e |\n\n## Test Cases")
        errors, info = validate([first], SRS)
        self.assertEqual(errors, ["BR-001: no active TC, not in Not Covered or Open Questions"])
        self.assertIn("Coverage: 1/3 requirements, in Not Covered or Open Questions: FR-02", info)
        second = doc(tc("003"), tc("004")).replace("FR-01", "BR-001")
        self.assertEqual(validate([first, second], SRS)[0], [])

    def test_unknown_or_removed_requirement_is_reported(self):
        cases = doc(tc("001"), tc("002")).replace("Requirement:** FR-01", "Requirement:** FR-01, FR-02, BR-001, FR-03", 1)
        self.assertEqual(validate([cases], SRS)[0], ["TC-LOGIN-001: FR-03 is not defined (or is removed) in srs.md"])

    def test_ids_of_other_documents(self):
        cases = doc(tc("001"), tc("002")).replace("Requirement:** FR-01", "Requirement:** SRS-LOGIN#FR-01, CR-018#D-02")
        self.assertEqual(validate([cases], ids=["SRS-LOGIN#FR-01", "CR-018#D-02"])[0], [])
        errors, _ = validate([cases], ids=["SRS-PAY#FR-01"])
        self.assertEqual(errors, ["SRS-PAY#FR-01: no active TC, not in Not Covered or Open Questions"])

    def test_id_that_is_a_prefix_of_another_id_is_not_covered(self):
        cases = doc(tc("001"), tc("002")).replace("Requirement:** FR-01", "Requirement:** API-PAY-CREATE")
        self.assertTrue(validate([cases], ids=["API-PAY"])[0])


if __name__ == "__main__":
    unittest.main()
