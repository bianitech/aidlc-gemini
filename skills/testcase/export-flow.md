# Export Flow — Export Excel (step 7)

> Read when the user asks to export test cases to Excel/xlsx (`SKILL.md` step 7). Not requested → do not read this file.

1. Identify the source markdown file: `{spec_dir}/testcases/{name}.md`. The `{version}` in the xlsx file name comes from this file's frontmatter — the xlsx file is a snapshot sent to testers, so keep the version in the name to tell sent copies apart.
2. `{name}-{version}.xlsx` with the same version already exists (a copy already sent to testers) → ask the user whether to overwrite or bump the version first, since overwriting loses the copy testers are holding.
3. Choose the script by the project's template:

   **`{template_dir}/testcase.xlsx` exists:**
   ```bash
   python3 <skill-dir>/scripts/export_xls_with_template.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --template "{template_dir}/testcase.xlsx" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

   **No template:**
   ```bash
   python3 <skill-dir>/scripts/export_xls.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

   `<skill-dir>` = the `testcase` skill directory (containing `SKILL.md`). The scripts need the `openpyxl` package; missing → ask the user before installing it (`shared/conventions.md` § Actions requiring confirmation).

4. The user asks how to create or adjust the Excel template → `docs/excel-template-guide.md`.
