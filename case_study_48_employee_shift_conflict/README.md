# Case Study 48: Tuple-Based Employee Shift Conflict Detection

## 1. Problem Statement
Represent employee shifts as tuples, validate shift time intervals, compare pairs of shifts to detect overlapping assignments, and identify all employees with conflicting schedules.

## 2. Objectives
- Store immutable shift records as tuples: `(emp_id, emp_name, day, start_hour, end_hour)`.
- Unpack shift tuples to validate time bounds (`0 <= start < end <= 24`) and required fields.
- Use nested loops to compare shift pairs for the same employee on the same day.
- Detect overlaps (`start1 < end2 and start2 < end1`), compute overlap windows, and list conflicted employees without duplicates.

## 3. Assumptions
- Shift hours are integer hours on a 24-hour clock (`0` to `24`).
- Back-to-back shifts sharing an exact boundary (e.g., `08:00–12:00` and `12:00–17:00`) are adjacent, not overlapping.
- Day comparisons are case-insensitive (`Mon` matches `mon`).

## 4. Algorithm
1. Start and load the list of shift tuples.
2. Iterate through `shifts`, unpack `(emp_id, emp_name, day, start_hr, end_hr)`, and separate into `valid_shifts` and `invalid_shifts` (`start_hr >= end_hr` or out-of-range/missing fields).
3. Print validation summary and any flagged invalid shift tuples.
4. Compare all pairs `(i, j)` with `j > i` in `valid_shifts`:
   - Unpack both shift tuples.
   - If `id1 == id2` and `day1.lower() == day2.lower()`:
     - If `s1 < e2 and s2 < e1`:
       - Compute `overlap_start = max(s1, s2)` and `overlap_end = min(e1, e2)`.
       - Append nested conflict tuple `(id1, name1, day1, (s1, e1), (s2, e2), (overlap_start, overlap_end))` to `conflicts`.
       - Append `id1` to `conflicted_employees` if not already present.
5. Unpack each conflict tuple (including nested interval tuples) and print the conflict report.
6. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load list of shift tuples]
    B --> C[Unpack & validate each tuple]
    C --> D[Flag invalid shifts; keep valid_shifts]
    D --> E[Nested loop i, j > i over valid_shifts]
    E --> F{Same emp_id & day?}
    F -- No --> E
    F -- Yes --> G{s1 < e2 and s2 < e1?}
    G -- No --> E
    G -- Yes --> H[Compute overlap window & append conflict tuple]
    H --> I[Add emp_id to conflicted_employees if new] --> E
    E --> J[Print detailed conflict report] --> K([Stop])
```

## 6. Pseudocode
```text
BEGIN
  READ shifts
  FOR EACH (eid, ename, day, st, en) IN shifts DO
    IF eid == "" OR day == "" OR st < 0 OR en > 24 OR st >= en THEN
      APPEND TO invalid_shifts
    ELSE
      APPEND TO valid_shifts
    ENDIF
  ENDFOR
  FOR i = 0 TO LENGTH(valid_shifts) - 1 DO
    UNPACK (id1, name1, day1, s1, e1) = valid_shifts[i]
    FOR j = i + 1 TO LENGTH(valid_shifts) - 1 DO
      UNPACK (id2, name2, day2, s2, e2) = valid_shifts[j]
      IF id1 == id2 AND LOWER(day1) == LOWER(day2) AND s1 < e2 AND s2 < e1 THEN
        ov_s = (s1 > s2) ? s1 : s2
        ov_e = (e1 < e2) ? e1 : e2
        APPEND (id1, name1, day1, (s1, e1), (s2, e2), (ov_s, ov_e)) TO conflicts
      ENDIF
    ENDFOR
  ENDFOR
  PRINT conflicts AND conflicted_employees
END
```

## 7. Python Source Code
- Source File: [`employee_shift_conflict.py`](./employee_shift_conflict.py)
- Uses only tuples, nested tuples, tuple unpacking, lists, nested loops, and conditionals.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `E101` Mon `9-13` & `12-16` | Conflict detected, overlap `12:00-13:00` | `CONFLICT -> E101 (Kavya) on Mon: [09:00-13:00] vs [12:00-16:00] (Overlap: 12:00-13:00)` | Pass |
| TC-02 | `E102` Mon `8-12` & `12-17` | Adjacent shifts, NO conflict | Not flagged as conflict | Pass |
| TC-03 | `E103` Wed `14-18` & `15-17` | Contained overlap `15:00-17:00` | `CONFLICT -> E103 (Neha) on Wed: [14:00-18:00] vs [15:00-17:00] (Overlap: 15:00-17:00)` | Pass |
| TC-04 | `E104` Thu `18-15` | Invalid interval flagged | `! (E104, Arjun, Thu, 18:00-15:00) -> Invalid time interval` | Pass |
| TC-05 | Custom `E01` Mon `9-13` & `11-15` | Overlap `11:00-13:00` detected | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Tuple packing and unpacking allow shift records and overlap windows to stay structured and readable while nested-loop interval comparisons accurately isolate scheduling conflicts and invalid intervals.
