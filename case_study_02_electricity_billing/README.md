# Case Study 02: Progressive Electricity Billing

## 1. Problem Statement
Calculate monthly household electricity bills using progressive consumption slabs, fixed charges, surcharges, and rebates, then compare bills across several months to identify unusual consumption spikes.

## 2. Objectives
- Compute progressive energy charges across tiered unit slabs (`0–100`, `101–200`, `201–300`, `>300`).
- Apply fixed monthly charges, a surcharge for high consumption, and a rebate for low consumption.
- Validate monthly unit readings and reject invalid negative inputs.
- Compare consecutive valid monthly bills and flag unusual month-over-month increases (`> 25%`).

## 3. Assumptions
- Consumption is measured in whole integer kilowatt-hours (`kWh`).
- Slab rates: `Rs 1.50/unit` (0–100), `Rs 2.50/unit` (101–200), `Rs 4.00/unit` (201–300), `Rs 6.00/unit` (>300).
- Fixed monthly meter charge is `Rs 75.00`.
- A `10%` surcharge on energy charge applies when units exceed `300`.
- A `5%` rebate on energy charge applies when units are `<= 100`.
- An increase exceeding `25%` compared to the previous valid month's bill is classified as an unusual spike.

## 4. Algorithm
1. Start the program and display the menu (sample test cases or custom readings).
2. Store monthly readings as a list of `(month, units)` tuples.
3. Initialize `fixed_charge = 75.0`, `unusual_increase_pct = 25.0`, and `prev_bill = -1.0`.
4. For each `(month, units)` tuple:
   - Unpack `month` and `units`.
   - If `units < 0`, print an invalid reading error and continue to the next record.
   - Compute `energy_charge` using progressive `if-elif-else` slab ranges.
   - Set `surcharge = 0.10 * energy_charge` if `units > 300`, else `0.0`.
   - Set `rebate = 0.05 * energy_charge` if `units <= 100`, else `0.0`.
   - Compute `total_bill = energy_charge + fixed_charge + surcharge - rebate`.
   - If `prev_bill > 0`, compute percentage change `((total_bill - prev_bill) / prev_bill) * 100` and flag as `SPIKE` if `> 25.0%`.
   - Update `prev_bill` and `prev_month`, and store `(month, units, total_bill)` in `valid_bills`.
5. Loop over `valid_bills` to calculate total, average, highest, and lowest monthly bills.
6. Print the itemized monthly table, summary statistics, and list of unusual increases.
7. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read list of month-unit tuples]
    B --> C{More records?}
    C -- No --> D[Compute average, max, min bills]
    D --> E[Print summary & spikes]
    E --> F([Stop])
    C -- Yes --> G[Unpack month, units]
    G --> H{units < 0?}
    H -- Yes --> I[Print Invalid Reading] --> C
    H -- No --> J[Calculate slab energy charge]
    J --> K[Apply surcharge if units > 300 or rebate if units <= 100]
    K --> L[total_bill = energy + fixed + surcharge - rebate]
    L --> M{prev_bill > 0 and pct_change > 25%?}
    M -- Yes --> N[Flag SPIKE & record]
    M -- No --> O[Status = Normal]
    N --> P[Update prev_bill & store valid bill]
    O --> P
    P --> C
```

## 6. Pseudocode
```text
BEGIN
  SET fixed_charge = 75.0, spike_limit = 25.0, prev_bill = -1.0
  READ readings as list of (month, units)
  FOR EACH (month, units) IN readings DO
    IF units < 0 THEN
      PRINT month, "INVALID READING"
      CONTINUE
    ENDIF
    IF units <= 100 THEN
      energy = units * 1.50
    ELSE IF units <= 200 THEN
      energy = 150 + (units - 100) * 2.50
    ELSE IF units <= 300 THEN
      energy = 150 + 250 + (units - 200) * 4.00
    ELSE
      energy = 150 + 250 + 400 + (units - 300) * 6.00
    ENDIF
    surcharge = (units > 300) ? 0.10 * energy : 0.0
    rebate = (units <= 100) ? 0.05 * energy : 0.0
    total = energy + fixed_charge + surcharge - rebate
    IF prev_bill > 0 AND ((total - prev_bill) / prev_bill) * 100 > spike_limit THEN
      RECORD spike
    ENDIF
    SET prev_bill = total
    APPEND (month, units, total) TO valid_bills
  ENDFOR
  COMPUTE average, highest, lowest from valid_bills
  PRINT report
END
```

## 7. Python Source Code
- Source File: [`electricity_billing.py`](./electricity_billing.py)
- Uses only variables, operators, `if-elif-else`, `for`/`while` loops, strings, lists, tuples, and tuple unpacking.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `("Jan", 85)` | Energy `127.50`, Rebate `6.38`, Total `196.12`, Normal | Energy `127.50`, Rebate `6.38`, Total `196.12`, Normal | Pass |
| TC-02 | `("Feb", 120)` after Jan | Total `275.00`, `SPIKE (+40.2%)` | Total `275.00`, `SPIKE (+40.2%)` | Pass |
| TC-03 | `("May", 340)` after Apr (`515.00`) | Energy `1040.00`, Surcharge `104.00`, Total `1219.00`, `SPIKE (+136.7%)` | Energy `1040.00`, Surcharge `104.00`, Total `1219.00`, `SPIKE (+136.7%)` | Pass |
| TC-04 | `("Sep", -15)` | Flagged as `INVALID READING` and skipped from average | Flagged `INVALID READING`; summary computed over 3 valid months | Pass |
| TC-05 | Custom input (`Jan:90, Feb:250, Mar:350`) | Custom table with slab totals and spike detection | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
The program accurately models multi-slab electricity billing, conditional surcharges and rebates, invalid input handling, and month-to-month spike detection using only core syllabus constructs such as tuples, tuple unpacking, lists, conditionals, and loops.
