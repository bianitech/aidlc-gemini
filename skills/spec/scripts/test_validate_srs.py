"""Run: python -m unittest test_validate_srs (from this folder)."""

import unittest

from validate_srs import validate

SRS = """---
name: srs-login
---

## 2. Business Rules

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Khóa tài khoản sau 5 lần sai mật khẩu. | user request | |

## 3. Screen Specification

### 3.1 WF-01: Đăng nhập

| ID | Desc | Reference / Image |
|----|------|-------------------|
| WF-01 | Màn hình đăng nhập | ![](wireframes/[WF-01]_login.png) |

| ID | Desc | Label | Validation | Behavior |
|----|------|-------|------------|----------|
| UI-01 | Ô mật khẩu | Mật khẩu | On submit: Trống → ERR-001 | |
| UI-02 | Nút đăng nhập | Đăng nhập | | FR-01 |

| ID | Trigger | Main Flow | Alternative / Error |
|----|---------|-----------|---------------------|
| FR-01 | Nhấn UI-02 | 1. Kiểm tra mật khẩu | Sai quá số lần theo BR-001 → khóa |

## 4. Error Messages

| ID | Message | Note |
|----|---------|------|
| ERR-001 | Vui lòng nhập mật khẩu | |

<!-- BR-xx, FR-xx: comment không tính -->
"""


class ValidateSrsTest(unittest.TestCase):
    def test_valid_srs_has_no_errors(self):
        self.assertEqual(validate(SRS), [])

    def test_reports_wrong_format_orphan_ref_and_duplicate(self):
        text = SRS.replace("→ ERR-001 |", "→ ERR-002 |").replace("theo BR-001", "theo BR-01")
        text += "| FR-01 | Trùng | | |\n"
        errors = "\n".join(validate(text))
        self.assertIn("BR-01: wrong format", errors)
        self.assertIn("ERR-002: referenced but not defined", errors)
        self.assertIn("FR-01: defined 2 times", errors)
        self.assertIn("BR-001: not referenced", errors)


if __name__ == "__main__":
    unittest.main()
