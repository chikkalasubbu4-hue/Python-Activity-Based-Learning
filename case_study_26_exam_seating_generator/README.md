# Case Study 26: Nested Loop Examination Seating Generator

## 1. Problem Statement
Generate an examination hall seating arrangement with row (`R1`, `R2`, ...) and column (`C1`, `C2`, ...) identifiers, reserved positions, optional alternate seating restrictions, fixed classroom capacities, and detection of unseated students when capacity is exceeded.

## 2. Objectives
- Represent a 2D classroom seating layout using nested lists and nested `for` loops.
- Preserve reserved positions (`[ RES ]`) before allocating students.
- Enforce optional checkerboard alternate seating (`(r + c) % 2 == 0`) to prevent adjacent cheating.
- Track total capacity, occupied seats, vacant usable seats, and overflow/unseated student roll numbers.

## 3. Assumptions
- Classroom dimensions are positive integers (`1 <= rows <= 10`, `1 <= cols <= 10`).
- Reserved seat positions are represented as `(row_index, col_index)` tuples.
- When alternate seating is enabled, seats where `(r + c) % 2 != 0` are marked `[ --- ]` and left unoccupied.
- Students are assigned sequentially from the provided roll-number list.

## 4. Algorithm
1. Start and load configuration tuple `(label, rows, cols, reserved_seats, alternate_mode, students)`.
2. Initialize an empty `grid` list and counters (`student_idx`, `reserved_count`, `blocked_alt_count`, `vacant_usable`).
3. Using nested `for` loops (`r` from `0` to `rows - 1`, `c` from `0` to `cols - 1`):
   - Check if `(r, c)` is in `reserved_seats`. If yes, append `[ RES ]`.
   - Else if `alternate_mode` is `True` and `(r + c) % 2 != 0`, append `[ --- ]`.
   - Else if `student_idx < len(students)`, assign `students[student_idx]` and increment `student_idx`.
   - Else append `[EMPTY]` and increment `vacant_usable`.
4. Print column headers (`C1..Cn`) and each row prefixed with `R1..Rm`.
5. Collect any remaining students from `student_idx` onward into `unseated`.
6. Print capacity breakdown and unseated student warning if any remain.
7. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read rows, cols, reserved_seats, alternate_mode, students]
    B --> C[Outer loop r = 0 to rows-1]
    C --> D[Inner loop c = 0 to cols-1]
    D --> E{Is r,c reserved?}
    E -- Yes --> F[Mark RES]
    E -- No --> G{alternate_mode and r+c odd?}
    G -- Yes --> H[Mark ---]
    G -- No --> I{student_idx < len students?}
    I -- Yes --> J[Assign student roll & increment idx]
    I -- No --> K[Mark EMPTY]
    F --> L[Next column/row]
    H --> L
    J --> L
    K --> L
    L --> M[Print grid with R/C labels & capacity summary]
    M --> N([Stop])
```

## 6. Pseudocode
```text
BEGIN
  READ rows, cols, reserved_seats, alternate_mode, students
  SET student_idx = 0
  FOR r = 0 TO rows - 1 DO
    CREATE row_list
    FOR c = 0 TO cols - 1 DO
      IF (r, c) IN reserved_seats THEN
        APPEND "[ RES ]" TO row_list
      ELSE IF alternate_mode AND (r + c) MOD 2 != 0 THEN
        APPEND "[ --- ]" TO row_list
      ELSE IF student_idx < LENGTH(students) THEN
        APPEND "[" + students[student_idx] + "]" TO row_list
        student_idx = student_idx + 1
      ELSE
        APPEND "[EMPTY]" TO row_list
      ENDIF
    ENDFOR
    APPEND row_list TO grid
  ENDFOR
  PRINT grid WITH C1..Ccols AND R1..Rrows
  PRINT summary AND unseated students IF student_idx < LENGTH(students)
END
```

## 7. Python Source Code
- Source File: [`exam_seating_generator.py`](./exam_seating_generator.py)
- Uses only nested loops, nested lists, tuples, conditionals, strings, and counters.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `4x5`, Alternate `ON`, Reserved `(0,0),(3,4)`, `12` students (`CS101..CS112`) | `2` reserved, `9` alternate-blocked, `9` seated, `3` unseated (`CS110..CS112`) | `2` reserved, `9` blocked, `9` seated, `3` unseated (`['CS110', 'CS111', 'CS112']`) | Pass |
| TC-02 | `3x4`, Alternate `OFF`, Reserved `(1,1)`, `14` students (`EC201..EC214`) | `1` reserved, `11` seated, `3` unseated (`EC212..EC214`) | `1` reserved, `0` blocked, `11` seated, `3` unseated (`['EC212', 'EC213', 'EC214']`) | Pass |
| TC-03 | Custom `3x4`, Alternate `ON`, Reserved `1,1`, `5` students | Partial seating with remaining `[EMPTY]` seats | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Nested loops combined with nested lists and coordinate tuples provide a clean, structured way to build examination seating matrices while enforcing reserved seats, alternate spacing, and fixed hall capacity limits.
