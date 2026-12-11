# Invalid Cases — Suggestion File

Used for the **completeness check after EP** (step 2.5 — Case invalid, item b) and as an **EG exception reference** (step 2.5 — Case invalid, item d).

Do not copy everything — only take cases that **fit the current spec** and that EP has not already identified.

---

## How to use

1. **Completeness check (after EP)**: Compare the list of identified invalid classes against this file. "Is there any common invalid type for this field type that EP has not identified?" → Add it if so.
2. **EG exception**: See the "Case Exception" part at the end of each field type to add cases that experience shows are prone to breaking.

---

## Text Field (Input, Textarea)

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty (required) | Enter nothing, submit | `""` (empty string) |
| Whitespace only | Enter only spaces/tabs | `"   "`, `"\t"` |
| Too short (minLength) | Fewer characters than the allowed min | 1 character when min=3 |
| Too long (maxLength) | Exceeds the allowed max | max+1 characters |
| Wrong data type | Enter numbers when plain text is required | Depends on context |

### Case Exception (EG)

- Only spaces, tabs, newlines: `"   \n  \t  "`
- HTML characters: `<script>alert(1)</script>`, `<b>bold</b>`
- SQL characters: `' OR 1=1 --`, `"; DROP TABLE users; --`
- Special Unicode: `"𝔥𝔢𝔩𝔩𝔬"` (Mathematical Fraktur), `"​"` (zero-width space)
- Emoji and special characters: `"test 🔥💯"`, `"test©®™"`
- Extremely long string: 10,000+ characters
- Null character: `"\0"` (null byte)
- Newline in the middle of the string: `"line1\nline2"`

---

## Email Field

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave the field blank | `""` |
| Missing @ | No @ character | `"testexample.com"` |
| Missing domain | Only the local part | `"test@"` |
| Missing TLD | Domain without an extension | `"test@example"` |
| Wrong format | Wrong format in various ways | `"@example.com"`, `"test@@example.com"` |
| Whitespace | Spaces in the email | `"test @example.com"`, `"test@ example.com"` |

### Case Exception (EG)

- Multiple @ signs: `"test@@example.com"`
- @ at the beginning: `"@example.com"`
- Domain starting with a dot: `"test@.example.com"`
- Dot at the end of the domain: `"test@example.com."`
- Invalid subdomain: `"test@exam_ple.com"` (underscore in hostname)
- Extremely long email (>254 characters per RFC 5321)
- Invalid special characters: `"te$st@example.com"`

---

## Phone Number Field

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave the field blank | `""` |
| Contains letters | Enter text instead of digits | `"abc123"`, `"09012345ab"` |
| Too short | Fewer than the minimum number of digits | `"0901"` |
| Too long | More than the maximum number of digits | `"090123456789012"` |
| Wrong prefix | Prefix invalid per the rules | `"1234567890"` (missing leading 0) |
| Disallowed special characters | Contains -, (, ) that are not allowed | Depends on the allowed format |

### Case Exception (EG)

- International phone number when the field only accepts domestic numbers: `"+84901234567"`
- All the same digit: `"0000000000"`, `"1111111111"`
- Spaces: `"090 123 4567"`
- Dots: `"090.123.4567"`

---

## Date / DateTime Field

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave the field blank | `""` |
| Wrong format | Does not match the required format | `"31-12-2024"` when `"YYYY-MM-DD"` is required |
| Non-existent date | Invalid date | `"2024-02-30"`, `"2024-13-01"` |
| Out of range | Before the min date or after the max date | Depends on the business rule |
| Past date (if only future is accepted) | Pick yesterday or earlier | Yesterday |
| Future date (if only past is accepted) | Pick tomorrow | Tomorrow |

### Case Exception (EG)

- Feb 29 of a non-leap year: `"2023-02-29"`
- The 31st of a 30-day month: `"2024-04-31"`
- Epoch 0: `"1970-01-01"` (check DB/system handling)
- Very large year: `"9999-12-31"` or `"10000-01-01"`
- Text only: `"hôm nay"`, `"now"`

---

## Number Field (Integer / Decimal)

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave the field blank | `""` |
| Contains letters | Enter text instead of numbers | `"abc"`, `"12a3"` |
| Negative number (if only positive is accepted) | Negative value | `-1`, `-100` |
| Out of range | Less than min or greater than max | Depends on the business rule |
| Decimal when an integer is required | Enter a decimal | `"1.5"` when the field is integer |

### Case Exception (EG)

- Zero when the business rule does not allow it: `0`
- Extremely large number: `2147483648` (INT overflow), `9007199254740993` (JS safe integer + 1)
- Precision errors: `0.1 + 0.2` (floating point), many decimal places: `1.123456789012345`
- Scientific notation: `"1e10"`, `"1.5e-3"`
- Number-like characters: `"١٢٣"` (Arabic-Indic digits)
- Comma instead of dot: `"1,500"` under a different locale

---

## Password Field

### Common invalid classes (depends on policy)

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave blank | `""` |
| Too short | Fewer than min length | `"abc"` when min=8 |
| Missing digit (if required) | No digit | `"abcdefgh"` |
| Missing uppercase (if required) | No uppercase | `"abc12345"` |
| Missing special character (if required) | No special char | `"Abc12345"` |
| Confirm password does not match | The 2 fields differ | password: `"Abc@1234"`, confirm: `"Abc@1235"` |

### Case Exception (EG)

- Password = username
- Password made of only 1 repeated character: `"aaaaaaaa"`
- Password with leading/trailing spaces: `" Abc@1234 "`
- Password containing tab/newline characters
- Extremely long password (>1000 characters) — check truncation or bcrypt timing

---

## URL Field

### Common invalid classes

| Class | Description | Test data example |
|-----|-------|----------------|
| Empty | Leave blank | `""` |
| Missing protocol | No http/https | `"www.example.com"` |
| Wrong protocol | Invalid protocol | `"ftp://example.com"` when only http/https is accepted |
| Non-existent domain | URL syntax is valid but the domain does not resolve | `"https://thisdoesnotexist12345.com"` |

### Case Exception (EG)

- URL with an unusual port: `"http://example.com:99999"`
- URL with a fragment: `"https://example.com#section"` (if fragments are not wanted)
- URL with credentials: `"https://user:pass@example.com"`
- Extremely long URL (>2048 characters)
- JavaScript protocol: `"javascript:alert(1)"` — XSS check
- Data URI: `"data:text/html,<h1>test</h1>"`

---

## File Upload

### Common invalid classes

| Class | Description | Example |
|-----|-------|-------|
| Disallowed file type | Wrong extension/MIME type | Upload .exe when only .pdf is accepted |
| File too large | Exceeds the size limit | 11MB file when the limit is 10MB |
| Empty file | File with 0 bytes | Empty file |

### Case Exception (EG)

- Fake file extension: rename `script.exe` to `image.jpg` (MIME type mismatch)
- Path traversal in filename: `"../../etc/passwd.pdf"`
- Filename with special characters: `"test<script>.pdf"`, `"test;rm -rf.jpg"`
- Double extension: `"malware.pdf.exe"`
- Large compressed file (zip bomb): small file that decompresses to an extremely large size

---

## Dropdown / Select Field

### Common invalid classes

| Class | Description |
|-----|-------|
| Nothing selected (required) | Keep the default value "Select..." |
| Value not in the list | Send a value that is not in the options (bypass UI) |

### Case Exception (EG)

- Request tampering: send an invalid value via the API (bypass frontend validation)
- Disabled option: send the value of a disabled option

---

## Multi-select / Checkbox

### Common invalid classes

| Class | Description |
|-----|-------|
| Nothing selected (required ≥1) | Submit without checking any item |
| Exceeds the maximum limit | Select more than the allowed max |
| Below the minimum limit | Select fewer than the allowed min |

---

## General notes

- **Each invalid class = 1 separate test case** (isolate the cause)
- Do not create a test case for every exception case — only take those that can realistically occur in the spec's domain
- Security-related cases (injection, XSS) → see also `security-cases.md`
