# Case Study 29: Password Policy Validation Engine

## 1. Problem Statement
Evaluate sample password strings against minimum length, character-category, consecutive repetition, whitespace, and prohibited-substring rules, explaining every failed condition for invalid passwords.

## 2. Objectives
- Check passwords against multiple independent security rules rather than stopping at the first failure.
- Inspect character categories using basic string traversal and character comparisons (`A-Z`, `a-z`, `0-9`, special characters).
- Detect runs of 3 or more consecutive identical characters via indexed loop scanning.
- Detect case-insensitive prohibited substrings and report all failed rules per password.

## 3. Assumptions
- Minimum password length is `8` characters.
- Allowed special characters are `!@#$%^&*()-_=+[]{};:,.<>?/`.
- Spaces and tabs are prohibited inside passwords.
- Prohibited substrings (`password`, `admin`, `1234`, `qwerty`, `welcome`) are checked case-insensitively.

## 4. Algorithm
1. Start and initialize `special_chars`, `prohibited_words`, and `min_length = 8`.
2. Read the list of password strings to validate.
3. For each password `pwd`:
   - Initialize an empty `reasons` list.
   - Check `len(pwd) < 8`; if true, append length failure reason.
   - Iterate character-by-character to set boolean flags: `has_upper`, `has_lower`, `has_digit`, `has_special`, `has_space`. Append reasons for any unmet flag.
   - Loop index `i` from `0` to `len(pwd) - 3` to check if `pwd[i] == pwd[i+1] == pwd[i+2]`; if true, append repetition reason.
   - Convert `pwd.lower()` and check each word in `prohibited_words`; append any matched substrings.
   - If `len(reasons) == 0`, mark `VALID`; otherwise mark `INVALID` and list every reason.
4. Print total valid and invalid counts.
5. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read password list]
    B --> C{More passwords?}
    C -- No --> D[Print Valid/Invalid Summary] --> Z([Stop])
    C -- Yes --> E[Initialize reasons list]
    E --> F[Check length >= 8]
    F --> G[Scan chars for upper, lower, digit, special, space]
    G --> H[Check 3 consecutive identical chars]
    H --> I[Check prohibited substrings case-insensitively]
    I --> J{len reasons == 0?}
    J -- Yes --> K[Print VALID & increment valid_count] --> C
    J -- No --> L[Print INVALID & all reasons] --> C
```

## 6. Pseudocode
```text
BEGIN
  SET min_length = 8
  SET prohibited_words = ["password", "admin", "1234", "qwerty", "welcome"]
  FOR EACH pwd IN passwords DO
    CREATE reasons = []
    IF LENGTH(pwd) < min_length THEN APPEND length_msg TO reasons
    SCAN ch IN pwd FOR upper, lower, digit, special, space flags
    APPEND missing category or whitespace messages TO reasons
    FOR i = 0 TO LENGTH(pwd) - 3 DO
      IF pwd[i] == pwd[i+1] AND pwd[i+1] == pwd[i+2] THEN
        APPEND repeat_msg TO reasons
        BREAK
      ENDIF
    ENDFOR
    FOR EACH bad IN prohibited_words DO
      IF bad IN LOWER(pwd) THEN APPEND bad TO matched
    ENDFOR
    IF LENGTH(matched) > 0 THEN APPEND prohibited_msg TO reasons
    IF LENGTH(reasons) == 0 THEN PRINT "VALID" ELSE PRINT "INVALID", reasons
  ENDFOR
END
```

## 7. Python Source Code
- Source File: [`password_policy_validator.py`](./password_policy_validator.py)
- Uses only strings, string indexing/methods, booleans, conditionals, loops, and lists.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `'Campus@2026'` | `VALID` | `VALID (Meets all security policy requirements)` | Pass |
| TC-02 | `'weak'` | `INVALID`: length, uppercase, digit, special | `INVALID` with all 4 failed conditions listed | Pass |
| TC-03 | `'Admin1234!'` | `INVALID`: prohibited substrings `admin`, `1234` | `INVALID`: `Contains prohibited substring(s): admin, 1234` | Pass |
| TC-04 | `'AAAbbb111@'` | `INVALID`: 3+ consecutive identical chars | `INVALID`: `Contains 3 or more consecutive identical characters.` | Pass |
| TC-05 | `'Good Pass#99'` | `INVALID`: contains whitespace | `INVALID`: `Contains whitespace, which is not allowed.` | Pass |
| TC-06 | Custom `'Strong#2026,weak123'` | 1 valid, 1 invalid | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
String traversal, character-range checks, and list-based error accumulation enable a clear rule engine that reports every failed password condition simultaneously.
