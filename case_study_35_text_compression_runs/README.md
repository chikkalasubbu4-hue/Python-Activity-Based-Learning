# Case Study 35: Text Compression Using Character Runs

## 1. Problem Statement
Encode a string by grouping consecutive repeated characters (Run-Length Encoding) and compare the original and encoded lengths, explicitly identifying cases where encoding is not beneficial.

## 2. Objectives
- Compress text strings by counting consecutive identical character runs using a `while` loop.
- Handle edge cases such as empty strings and inputs containing digits.
- Compare original and encoded lengths and calculate percentage reduction.
- Identify beneficial, neutral, and non-beneficial compression outcomes.

## 3. Assumptions
- Standard Run-Length Encoding (`<char><count>`) is used even for runs of length 1 (e.g., `A` -> `A1`).
- Input text ideally consists of non-digit characters so encoded counts remain unambiguous; if digits are present, a warning is displayed.
- Compression is considered beneficial only when `len(encoded) < len(original)`.

## 4. Algorithm
1. Start and read the list of input strings.
2. For each `text`:
   - If `len(text) == 0`, print `EMPTY STRING` and continue.
   - Scan `text` for digits (`'0' <= ch <= '9'`); display a warning if found.
   - Initialize `encoded = ""`, `current_char = text[0]`, `run_count = 1`, `i = 1`.
   - While `i < len(text)`:
     - If `text[i] == current_char`, increment `run_count`.
     - Else append `current_char + str(run_count)` to `encoded`, reset `current_char = text[i]`, `run_count = 1`.
     - Increment `i`.
   - Append the final `current_char + str(run_count)` to `encoded`.
   - Compute `orig_len = len(text)`, `enc_len = len(encoded)`, `diff = orig_len - enc_len`, and `ratio = (diff / orig_len) * 100`.
   - Classify as `BENEFICIAL`, `NEUTRAL`, or `NOT BENEFICIAL` based on `enc_len` vs `orig_len`.
3. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read input string text]
    B --> C{len text == 0?}
    C -- Yes --> D[Print EMPTY STRING] --> Z([Stop])
    C -- No --> E[Set current_char = text 0, run_count = 1, i = 1]
    E --> F{i < len text?}
    F -- Yes --> G{text i == current_char?}
    G -- Yes --> H[run_count = run_count + 1] --> I[i = i + 1] --> F
    G -- No --> J[Append current_char + str run_count to encoded]
    J --> K[Reset current_char = text i, run_count = 1] --> I
    F -- No --> L[Append final run to encoded]
    L --> M{enc_len < orig_len?}
    M -- Yes --> N[Print BENEFICIAL & % saved] --> Z
    M -- No --> O[Print NEUTRAL or NOT BENEFICIAL] --> Z
```

## 6. Pseudocode
```text
BEGIN
  READ text
  IF LENGTH(text) == 0 THEN
    PRINT "EMPTY STRING"
    STOP
  ENDIF
  SET encoded = "", current_char = text[0], run_count = 1, i = 1
  WHILE i < LENGTH(text) DO
    IF text[i] == current_char THEN
      run_count = run_count + 1
    ELSE
      encoded = encoded + current_char + STR(run_count)
      current_char = text[i]
      run_count = 1
    ENDIF
    i = i + 1
  ENDWHILE
  encoded = encoded + current_char + STR(run_count)
  IF LENGTH(encoded) < LENGTH(text) THEN
    PRINT "BENEFICIAL"
  ELSE IF LENGTH(encoded) == LENGTH(text) THEN
    PRINT "NEUTRAL"
  ELSE
    PRINT "NOT BENEFICIAL"
  ENDIF
END
```

## 7. Python Source Code
- Source File: [`text_compression_runs.py`](./text_compression_runs.py)
- Uses only strings, indexing, `while`/`for` loops, conditionals, and arithmetic operators.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `'AAABBBCCDAA'` | `'A3B3C2D1A2'`, Len `11 -> 10`, Beneficial (`9.1%`) | `'A3B3C2D1A2'`, Len `11 -> 10`, `BENEFICIAL (9.1% reduction)` | Pass |
| TC-02 | `'WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB'` | `'W12B1W12B3W24B1'`, Len `53 -> 15`, Beneficial (`71.7%`) | `'W12B1W12B3W24B1'`, Len `53 -> 15`, `BENEFICIAL (71.7% reduction)` | Pass |
| TC-03 | `'ABCDE'` | `'A1B1C1D1E1'`, Len `5 -> 10`, Not Beneficial | `'A1B1C1D1E1'`, Len `5 -> 10`, `NOT BENEFICIAL (Expanded by 5 chars)` | Pass |
| TC-04 | `'AABCC'` | `'A2B1C2'`, Len `5 -> 6`, Not Beneficial | `'A2B1C2'`, Len `5 -> 6`, `NOT BENEFICIAL (Expanded by 1 chars)` | Pass |
| TC-05 | `''` (empty) | `EMPTY STRING` | `EMPTY STRING (Nothing to compress).` | Pass |
| TC-06 | Custom `'XXXYYYYZZ'` | `'X3Y4Z2'`, Len `9 -> 6`, Beneficial | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Run-Length Encoding effectively compresses strings with long consecutive character runs while demonstrating why length comparison is essential to avoid expanding non-repetitive inputs.
