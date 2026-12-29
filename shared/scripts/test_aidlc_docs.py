"""Run: python -m unittest test_aidlc_docs (from this folder)."""

import tempfile
import unittest
from pathlib import Path

from aidlc_docs import build_index, check, frontmatter


def doc(doc_id, body="Nội dung\n", status="approved", traces="user prompt", when="sửa code"):
    return (
        f"---\nid: {doc_id}\ntype: t\nversion: 1.0.0\nstatus: {status}\n"
        f"traces: [{traces}]\nread_when:\n  - {when}\n---\n\n{body}"
    )


class AidlcDocsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.docs = Path(tmp.name)

    def write(self, rel, text):
        path = self.docs / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def assertError(self, expected):
        errors = check(self.docs)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(expected, errors[0])

    def test_frontmatter_lists_and_comments(self):
        meta = frontmatter('---\nid: A  # ghi chú\ntraces: [X, "Y"]\nread_when:\n  - một\n  - hai\n---\n')
        self.assertEqual(meta, {"id": "A", "traces": ["X", "Y"], "read_when": ["một", "hai"]})

    def test_clean_tree_and_skipped_input(self):
        self.write("system/srd/function-list.md", doc("SRD-FUNCTIONS", "| SRD-FN-001 | Đăng nhập |\n"))
        self.write("system/sad/README.md", doc("SAD", "Dùng `{x}` cho SRD-FN-001\n", traces="SRD-FUNCTIONS, SRD-FN-001"))
        self.write("system/brd/hlr.md", "Tài liệu khách hàng {x}\n")
        self.write("features/a/brief.md", "Dev viết {x}\n")
        self.assertEqual(check(self.docs), [])

    def test_index_is_generated_and_checked(self):
        self.write("services/api/README.md", doc("SVC-API", "<!-- index:start -->\n<!-- index:end -->\n"))
        self.write("services/api/tdd/nfr.md", doc("TDD-API-NFR", when="đo hiệu năng"))
        self.assertError("index is outdated")
        self.assertEqual(len(build_index(self.docs)), 1)
        text = (self.docs / "services/api/README.md").read_text(encoding="utf-8")
        self.assertIn("| [tdd/nfr.md](tdd/nfr.md) | đo hiệu năng |", text)
        self.assertEqual(check(self.docs), [])
        self.assertEqual(build_index(self.docs), [])

    def test_index_keeps_translated_header(self):
        self.write("services/api/README.md", doc("SVC-API", "<!-- index:start -->\n| File | Khi nào đọc |\n|---|---|\n<!-- index:end -->\n"))
        self.write("services/api/nfr.md", doc("NFR"))
        build_index(self.docs)
        self.assertIn("| File | Khi nào đọc |\n|---|---|\n| [nfr.md]", (self.docs / "services/api/README.md").read_text(encoding="utf-8"))
        self.assertEqual(check(self.docs), [])

    def test_missing_frontmatter(self):
        self.write("system/sad/security.md", "# Security\n")
        self.assertEqual(len(check(self.docs)), 6)

    def test_duplicate_doc_id(self):
        self.write("a.md", doc("X"))
        self.write("b.md", doc("X"))
        self.assertError("already used by a.md")

    def test_duplicate_item(self):
        self.write("system/srd/nfr.md", doc("N", "| SRD-NFR-001 | a |\n| SRD-NFR-001 | b |\n"))
        self.assertError("SRD-NFR-001 defined twice")

    def test_undefined_item(self):
        self.write("a.md", doc("A", "Theo SRD-FN-009\n"))
        self.assertError("SRD-FN-009 is not defined")

    def test_unknown_trace(self):
        self.write("a.md", doc("A", traces="docs/none.md#x"))
        self.assertError("trace docs/none.md#x not found")

    def test_trace_to_item_in_document(self):
        self.write("features/a/srs.md", doc("SRS-A", "| FR-01 | Tạo đơn |\n"))
        self.write("features/a/bd.md", doc("BD-A", traces="SRS-A#FR-01, SRS-A#FR-02"))
        self.assertError("trace SRS-A#FR-02: FR-02 is not defined")

    def test_item_of_other_document_in_body(self):
        self.write("system/srd/README.md", doc("SRD", "| OQ-01 | câu hỏi |\n"))
        self.write("features/a/srs.md", doc("SRS-A", "### 3.1 WF-01: Danh sách\n\nChờ SRD#OQ-01 và SRD#OQ-09.\n"))
        self.write("features/b/srs.md", doc("SRS-B", "Từ SRS-A#WF-01, SRS-C#FR-01.\n"))
        self.assertEqual(check(self.docs), [
            "features/a/srs.md: SRD#OQ-09 is not defined in system/srd/README.md",
            "features/b/srs.md: SRS-C#FR-01: document SRS-C not found",
        ])

    def test_active_change_is_checked_and_archive_is_not(self):
        self.write("changes/active/cr-001-x/scope.md", doc("CR-001", status="implemented").replace("read_when:\n  - x\n", ""))
        self.write("changes/active/cr-001-x/reviews/r1.md", "report")
        self.write("changes/archive/cr-000-y/scope.md", "cũ")
        self.assertEqual(check(self.docs), [])

    def test_index_in_api_folder(self):
        self.write("interfaces/contracts/api/leave/index.md", doc("API-LEAVE", "<!-- index:start -->\n<!-- index:end -->\n"))
        self.write("interfaces/contracts/api/leave/create-leave.md", doc("API-LEAVE-CREATE"))
        self.assertEqual(len(build_index(self.docs)), 1)
        self.assertEqual(check(self.docs), [])

    def test_status_rules(self):
        self.write("system/sad/README.md", doc("A", status="implemented"))
        self.write("features/a/srs.md", doc("C", status="implemented"))
        self.assertError("only for features/")

    def write_adr(self, number, status, extra=""):
        text = doc(f"ADR-{number}", status=status).replace("type: t\n", f"type: adr\n{extra}")
        self.write(f"decisions/adr/adr-{number}-x.md", text)

    def test_superseded_decision(self):
        self.write("decisions/README.md", doc("DECISIONS", "<!-- index:start -->\n<!-- index:end -->\n"))
        self.write_adr("0001", "Accepted")
        self.write_adr("0002", "Proposed", "supersedes: [ADR-0001]\nsuperseded-by:\n")
        build_index(self.docs)
        self.assertEqual(check(self.docs), [])
        self.assertIn("| (Proposed) sửa code |", (self.docs / "decisions/README.md").read_text(encoding="utf-8"))
        self.write_adr("0002", "Accepted", "supersedes: [ADR-0001]\n")
        build_index(self.docs)
        self.assertError("ADR-0001 does not have superseded-by ADR-0002")
        self.write_adr("0001", "Superseded", "superseded-by: ADR-0002\n")
        build_index(self.docs)
        self.assertEqual(check(self.docs), [])
        self.assertNotIn("adr-0001", (self.docs / "decisions/README.md").read_text(encoding="utf-8"))
        self.write_adr("0002", "Accepted")
        self.assertError("ADR-0002 does not list ADR-0001 in supersedes")

    def test_decision_status_and_file_name(self):
        self.write_adr("0001", "approved")
        self.assertError("invalid status approved")
        self.write_adr("0001", "Superseded")
        self.assertError("must go together")
        self.write_adr("0001", "Accepted")
        self.write("decisions/adr/adr-0009-y.md", doc("ADR-0002", status="Accepted").replace("type: t", "type: adr"))
        self.assertError("file name does not start with id ADR-0002")

    def test_placeholder_line_number(self):
        self.write("a.md", doc("A", "ok\n<!-- hướng dẫn -->\n"))
        self.assertError("a.md:12: placeholder")

    def test_root_readme_length(self):
        self.write("README.md", doc("DOCS", "a\n" * 100))
        self.assertError("must be under 100")


if __name__ == "__main__":
    unittest.main()
