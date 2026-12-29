# Export to Excel

The `.md` file is the original; the Excel file is a snapshot sent to testers, so its name includes the version.

1. If the source file is still `draft`, export it anyway, and remind the user that this version has not been approved yet.
2. Destination: the same directory, named `{name}-{version}.xlsx`. If a file with the same name already exists, ask the user whether to overwrite it or use another name, because testers may have already filled in results there.
3. Run:

   ```bash
   # The project has .aidlc/templates/testcase.xlsx
   python <skill-dir>/scripts/export_xls_with_template.py --input {file.md} --template .aidlc/templates/testcase.xlsx --output {file.xlsx}
   # No project-specific template
   python <skill-dir>/scripts/export_xls.py --input {file.md} --output {file.xlsx}
   ```

   If the `openpyxl` package is missing, ask the user before installing it.
4. Compare the number of test cases printed by the script with the number of test cases in the `.md` file, then tell the user the file path.

If the user wants to change the Excel layout: read `references/excel-template-guide.md`; the sample file to copy is `templates/testcase.xlsx`.
