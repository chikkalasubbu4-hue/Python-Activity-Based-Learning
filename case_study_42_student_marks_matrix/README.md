# Case Study 42: Student Marks Matrix Analysis

## 1. Problem Statement
Analyze a 2D matrix of student marks across multiple subjects, compute row-wise (student) and column-wise (subject) statistics, identify top performers (including ties), and detect subjects with low average performance.

## 2. Objectives
- Store multi-student, multi-subject marks in a nested list (`matrix[student][subject]`).
- Calculate row-wise totals, averages, highest, and lowest marks per student.
- Identify all top-performing students, handling tied maximum totals via tuples.
- Calculate column-wise class averages, highest/lowest scores, pass counts, and flag weak subjects below a threshold (`< 65.0`).

## 3. Assumptions
- Each mark is an integer between `0` and `100`.
- Passing mark in each subject is `40`.
- A subject whose class average falls below `65.0` is flagged as `LOW AVG`.
- Every student row has the exact same number of subject entries.

## 4. Algorithm
1. Start and initialize `students`, `subjects`, and nested list `matrix`.
2. Initialize `student_totals`, `student_avgs`, and `highest_total = -1`.
3. **Row-wise loop** (`i` from `0` to `num_students - 1`):
   - Traverse `matrix[i]` to compute `row_total`, `row_high`, `row_low`, and `row_avg`.
   - Update `highest_total` if `row_total > highest_total`.
   - Print student row summary.
4. Loop over `student_totals` to collect all `(name, total, avg)` tuples matching `highest_total` and print top performers.
5. **Column-wise loop** (`j` from `0` to `num_subjects - 1`):
   - Traverse `matrix[i][j]` across all students `i` to compute `col_total`, `col_high`, `col_low`, and `pass_cnt`.
   - Compute `col_avg = col_total / num_students`.
   - If `col_avg < 65.0`, flag as `LOW AVG` and append `(subjects[j], col_avg)` to `weak_subjects`.
6. Print subject-wise table and weak subjects summary.
7. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read students, subjects, nested list matrix]
    B --> C[Row-wise nested loop: compute student total, avg, high, low]
    C --> D[Find highest_total & collect all tied top performers]
    D --> E[Column-wise nested loop: compute subject avg, high, low, pass count]
    E --> F{col_avg < 65.0?}
    F -- Yes --> G[Flag LOW AVG & record weak subject] --> H[Next subject]
    F -- No --> I[Mark OK] --> H
    H --> J[Print full summary] --> K([Stop])
```

## 6. Pseudocode
```text
BEGIN
  READ students, subjects, matrix
  SET highest_total = -1
  FOR i = 0 TO num_students - 1 DO
    total = 0, high = matrix[i][0], low = matrix[i][0]
    FOR j = 0 TO num_subjects - 1 DO
      total = total + matrix[i][j]
      UPDATE high, low
    ENDFOR
    avg = total / num_subjects
    IF total > highest_total THEN highest_total = total
    PRINT students[i], total, avg, high, low
  ENDFOR
  COLLECT AND PRINT all students WITH total == highest_total
  FOR j = 0 TO num_subjects - 1 DO
    col_total = 0, pass_cnt = 0
    FOR i = 0 TO num_students - 1 DO
      col_total = col_total + matrix[i][j]
      IF matrix[i][j] >= 40 THEN pass_cnt = pass_cnt + 1
    ENDFOR
    col_avg = col_total / num_students
    IF col_avg < 65.0 THEN FLAG "LOW AVG"
  ENDFOR
END
```

## 7. Python Source Code
- Source File: [`student_marks_matrix.py`](./student_marks_matrix.py)
- Uses only nested lists, nested `for` loops, conditionals, tuples, and tuple unpacking.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | 5x4 sample matrix (`Bhavna` & `Divya` both sum to `356`) | Tied top performers `Bhavna` and `Divya` (`356`, `89.00%`) | Both `Bhavna` and `Divya` listed (`356`, `89.00%`) | Pass |
| TC-02 | Subject averages (`Math`, `Physics`, `Python`, `English`) | `76.00`, `70.00`, `83.40`, `73.80`; all `OK` (`>= 65.0`) | `76.00`, `70.00`, `83.40`, `73.80`; all `OK` | Pass |
| TC-03 | Custom 2x2 matrix (`Ravi: 85,90`, `Sita: 55,60`) | Top performer `Ravi`; `Math` avg `70.00` | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Traversing a 2D nested list by rows and columns cleanly separates student-level and subject-level analytics while accurately handling tied top scores via tuple unpacking.
