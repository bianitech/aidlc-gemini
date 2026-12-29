"""Run: python -m unittest test_validate_spec (from this folder)."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from validate_spec import main, validate, validate_bd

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
| WF-01 | Màn hình đăng nhập | ![](assets/[WF-01]_login.png) |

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


class ValidateSpecTest(unittest.TestCase):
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

    def test_ignores_ids_of_other_documents_and_removed_rows(self):
        text = SRS + "| BR-002 | [REMOVED] bỏ theo yêu cầu | | |\n\nXem SRS-USER#FR-09.\n"
        self.assertEqual(validate(text), [])

    def test_screen_without_wireframe_is_defined_by_its_heading(self):
        text = SRS.replace("| WF-01 | Màn hình đăng nhập | ![](assets/[WF-01]_login.png) |\n", "")
        self.assertNotEqual(text, SRS)
        self.assertEqual(validate(text), [])

    def test_bd_covers_every_fr_and_references_known_ids(self):
        self.assertEqual(validate_bd("| Đăng nhập | FR-01 |\n| OQ-07 | câu hỏi riêng của BD |", SRS), [])
        self.assertEqual(
            validate_bd("| Đăng nhập | FR-02 |", SRS),
            ["FR-02: not defined in srs.md", "FR-01: not covered by any flow"],
        )

    def test_folder_without_srs_is_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "bd.md").write_text("FR-01", encoding="utf-8")
            out = io.StringIO()
            with mock.patch("sys.argv", ["validate_spec.py", folder]), contextlib.redirect_stdout(out):
                self.assertEqual(main(), 1)
        self.assertIn("ERROR srs.md: not found", out.getvalue())


if __name__ == "__main__":
    unittest.main()
