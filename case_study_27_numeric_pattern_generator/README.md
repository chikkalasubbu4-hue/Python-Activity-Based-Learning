# Case Study 27: Advanced Numeric Pattern Generator

## 1. Problem Statement
Produce a hollow numeric diamond or symmetric palindromic numerical diamond pattern based on user-specified dimensions, validating invalid dimensions and maintaining carefully aligned formatted output.

## 2. Objectives
- Generate aligned hollow numeric diamond and symmetric numeric diamond patterns using nested `for` loops.
- Validate pattern dimensions (`2 <= n <= 9`) so single-digit alignment remains intact.
- Reject invalid or out-of-range dimensions with clear error messages.

## 3. Assumptions
- Half-height dimension `n` must be an integer in the range `2` to `9` (inclusive) so each printed digit occupies a single character width and keeps spacing aligned.
- Both upper (`1..n`) and lower (`n-1..1`) halves are printed to form a complete diamond of `2n - 1` rows.

## 4. Algorithm
1. Start and read pattern requests `(pattern_type, n)`.
2. For each request:
   - Unpack `p_type` and `n`.
   - Validate `2 <= n <= 9`. If invalid, print a validation error and continue to the next request.
   - If `p_type == "hollow"`:
     - Loop `i` from `1` to `n` (upper half) and `n - 1` down to `1` (lower half).
     - Print `n - i` double spaces for indentation.
     - Loop `j` from `1` to `2*i - 1`; print `i` when `j == 1` or `j == 2*i - 1`, otherwise print spaces.
   - If `p_type == "symmetric"`:
     - Loop `i` from `1` to `n` (upper half) and `n - 1` down to `1` (lower half).
     - Print `n - i` double spaces, then numbers `1..i`, then numbers `i-1..1`.
3. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read pattern_type and dimension n]
    B --> C{2 <= n <= 9?}
    C -- No --> D[Print VALIDATION ERROR] --> Z([Stop])
    C -- Yes --> E{pattern_type == hollow?}
    E -- Yes --> F[Nested loops: print border i at j=1 and j=2i-1] --> Z
    E -- No --> G[Nested loops: print 1..i and i-1..1] --> Z
```

## 6. Pseudocode
```text
BEGIN
  READ p_type, n
  IF n < 2 OR n > 9 THEN
    PRINT "VALIDATION ERROR"
    STOP
  ENDIF
  IF p_type == "hollow" THEN
    FOR i IN [1..n, n-1..1] DO
      PRINT (n - i) * "  "
      FOR j = 1 TO (2 * i - 1) DO
        IF j == 1 OR j == (2 * i - 1) THEN PRINT i ELSE PRINT "  "
      ENDFOR
    ENDFOR
  ELSE IF p_type == "symmetric" THEN
    FOR i IN [1..n, n-1..1] DO
      PRINT (n - i) * "  "
      FOR num = 1 TO i DO PRINT num
      FOR num = i - 1 DOWNTO 1 DO PRINT num
    ENDFOR
  ENDIF
END
```

## 7. Python Source Code
- Source File: [`numeric_pattern_generator.py`](./numeric_pattern_generator.py)
- Uses only variables, conditionals, nested `for` loops, strings, lists, and tuples.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `("hollow", 5)` | 9-row aligned hollow numeric diamond (`1` at tips, `5` at widest row) | 9-row aligned hollow numeric diamond printed | Pass |
| TC-02 | `("symmetric", 5)` | 9-row palindromic diamond (`1` to `1 2 3 4 5 4 3 2 1` and back) | 9-row symmetric numeric diamond printed | Pass |
| TC-03 | `("hollow", 1)` | `VALIDATION ERROR` (dimension `< 2`) | `VALIDATION ERROR` printed | Pass |
| TC-04 | `("symmetric", 12)` | `VALIDATION ERROR` (dimension `> 9`) | `VALIDATION ERROR` printed | Pass |
| TC-05 | Custom `("hollow", 4)` | 7-row hollow numeric diamond | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Nested `for` loops with calculated indentation and boundary checks reliably produce symmetric and hollow numeric diamond patterns while enforcing dimension constraints for clean alignment.
