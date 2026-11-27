# Case Study 12: Attendance Recovery Computation

## 1. Problem Statement
Calculate a student's current attendance percentage and determine the minimum number of classes required to reach an eligibility threshold under different future attendance scenarios (100%, 90%, and 80% attendance rates).

## 2. Objectives
- Validate attendance inputs (`total > 0`, `0 <= attended <= total`, `0 < threshold <= 100`).
- Compute current attendance percentage and classify students as eligible or short of attendance.
- Calculate the safe absence buffer for students who are already eligible.
- Simulate multiple future attendance scenarios using `while` loops to find exact recovery class counts.

## 3. Assumptions
- Attendance is evaluated strictly against a user-specified or default `75.0%` eligibility threshold.
- Future attendance scenarios follow repeating attendance blocks: `1/1` (100%), `9/10` (90%), and `4/5` (80%).
- If a scenario's rate is less than or equal to the target threshold (e.g., trying to reach `100%` with `90%` attendance), recovery is flagged as impossible.
- Simulations are capped at `5000` future classes to avoid infinite loops on extreme edge cases.

## 4. Algorithm
1. Start and select built-in test cases or custom student input.
2. Unpack `(student_name, attended, total, threshold)`.
3. Validate `total > 0`, `0 <= attended <= total`, and `0 < threshold <= 100`.
4. Compute `current_pct = (attended / total) * 100`.
5. If `current_pct >= threshold`:
   - Mark student as `ALREADY ELIGIBLE`.
   - Increment simulated total in a `while` loop while `(attended / (sim_total + 1)) * 100 >= threshold` to find the absence buffer.
6. Otherwise:
   - For each `(scenario_label, gain_per_block, block_size)` in `scenarios`:
     - Check whether `scenario_rate > threshold`.
     - Loop step-by-step adding attended/missed classes according to `step_index % block_size < gain_per_block` until `(sim_att / sim_tot) * 100 >= threshold`.
     - Display the required future class count and final attendance ratio.
7. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Unpack student_name, attended, total, threshold]
    B --> C{Valid inputs?}
    C -- No --> D[Print INVALID DATA] --> Z([Stop])
    C -- Yes --> E[current_pct = attended / total * 100]
    E --> F{current_pct >= threshold?}
    F -- Yes --> G[Compute safe absence buffer via loop] --> Z
    F -- No --> H[Iterate over future attendance scenarios]
    H --> I{scenario_rate > threshold?}
    I -- No --> J[Print Cannot recover] --> H
    I -- Yes --> K[Loop adding classes until sim_pct >= threshold]
    K --> L[Print required future classes]
    L --> H
```

## 6. Pseudocode
```text
BEGIN
  READ (student_name, attended, total, threshold)
  IF total <= 0 OR attended < 0 OR attended > total OR threshold <= 0 OR threshold > 100 THEN
    PRINT "INVALID DATA"
    STOP
  ENDIF
  current_pct = (attended / total) * 100
  IF current_pct >= threshold THEN
    missable = 0
    WHILE (attended / (total + missable + 1)) * 100 >= threshold DO
      missable = missable + 1
    ENDWHILE
    PRINT "ALREADY ELIGIBLE, buffer =", missable
  ELSE
    FOR EACH (label, gain, block) IN scenarios DO
      IF (gain / block) * 100 <= threshold THEN
        PRINT "Cannot recover"
      ELSE
        sim_att = attended, sim_tot = total, added = 0, step = 0
        WHILE (sim_att / sim_tot) * 100 < threshold AND added < 5000 DO
          IF (step MOD block) < gain THEN
            sim_att = sim_att + 1
          ENDIF
          sim_tot = sim_tot + 1
          added = added + 1
          step = step + 1
        ENDWHILE
        PRINT label, added, sim_att, sim_tot
      ENDIF
    ENDFOR
  ENDIF
END
```

## 7. Python Source Code
- Source File: [`attendance_recovery.py`](./attendance_recovery.py)
- Uses only variables, arithmetic/relational operators, `if-elif-else`, `for`/`while` loops, lists, tuples, and unpacking.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | Ananya (`52/80`, `75%`) | `65.00%`; `32` classes at 100%, `48` at 90%, `144` at 80% | `65.00%`; `32` (`84/112`), `48` (`96/128`), `144` (`168/224`) | Pass |
| TC-02 | Rohan (`68/80`, `75%`) | `85.00%`, Already eligible, buffer `10` classes | `85.00%`, Already eligible, buffer `10` classes | Pass |
| TC-03 | Meera (`20/60`, `75%`) | `33.33%`; `100` classes at 100%, `164` at 90%, `484` at 80% | `33.33%`; `100` (`120/160`), `164` (`168/224`), `484` (`408/544`) | Pass |
| TC-04 | Invalid (`85/80`, `75%`) | Reject with `INVALID DATA` | `INVALID DATA` printed | Pass |
| TC-05 | Custom (`Kiran, 45/70, 75%`) | Compute recovery counts for custom student | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
This solution uses iterative simulation with `while` loops and tuple unpacking to determine exact attendance recovery paths across multiple realistic attendance scenarios while safely validating invalid inputs.
