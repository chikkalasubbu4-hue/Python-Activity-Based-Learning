# Case Study 46: Inventory Matrix Reconciliation

## 1. Problem Statement
Compare product stock quantities across multiple warehouses against target stock levels using nested lists, identify shortages and surpluses, and calculate inter-warehouse stock transfers required to meet targets along with any remaining unmet shortages.

## 2. Objectives
- Store warehouse-by-product current stock and target stock levels in 2D nested lists.
- Calculate cell-by-cell variance (`stock - target`) and classify each entry as `SURPLUS`, `SHORTAGE`, or `BALANCED`.
- Match surpluses to shortages per product and generate `(from_warehouse, to_warehouse, product, qty)` transfer tuples.
- Identify any remaining unmet demand requiring external procurement.

## 3. Assumptions
- Stock and target quantities are non-negative integers.
- Only positive surpluses (`stock > target`) can be transferred out so no warehouse drops below its own target.
- Transfers occur strictly within the same product across different warehouses.

## 4. Algorithm
1. Start and read `warehouses`, `products`, `stock_matrix`, and `target_matrix`.
2. Compute `variance_matrix[w][p] = stock_matrix[w][p] - target_matrix[w][p]` using nested `for` loops, printing the status table.
3. For each product `p`:
   - Collect `[warehouse_index, surplus_qty]` into `surplus_list` and `[warehouse_index, deficit_qty]` into `deficit_list`.
   - Use two pointers (`s_idx`, `d_idx`) in a `while` loop to match available surplus to needed deficit:
     - `move_qty = min(avail, needed)`.
     - Append `(warehouses[src_w], warehouses[dst_w], products[p], move_qty)` to `transfers`.
     - Subtract `move_qty` from both balances and advance exhausted pointers.
   - Record any remaining positive deficits into `unmet_shortages`.
4. Unpack and print all recommended transfers and remaining unmet shortages.
5. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read stock_matrix & target_matrix]
    B --> C[Nested loops: compute variance = stock - target]
    C --> D[For each product p]
    D --> E[Build surplus_list and deficit_list]
    E --> F{Both lists have remaining items?}
    F -- Yes --> G[Move min of avail, needed & record transfer tuple]
    G --> H[Update balances & advance exhausted pointer] --> F
    F -- No --> I{Any remaining deficits?}
    I -- Yes --> J[Record in unmet_shortages] --> K[Next product]
    I -- No --> K
    K --> L[Unpack & print transfers and unmet shortages] --> M([Stop])
```

## 6. Pseudocode
```text
BEGIN
  READ warehouses, products, stock_matrix, target_matrix
  FOR w = 0 TO nw - 1 DO
    FOR p = 0 TO np - 1 DO
      variance[w][p] = stock_matrix[w][p] - target_matrix[w][p]
    ENDFOR
  ENDFOR
  FOR p = 0 TO np - 1 DO
    BUILD surplus_list, deficit_list from variance[*][p]
    s_idx = 0, d_idx = 0
    WHILE s_idx < LENGTH(surplus_list) AND d_idx < LENGTH(deficit_list) DO
      move_qty = MIN(avail, needed)
      APPEND (warehouses[src], warehouses[dst], products[p], move_qty) TO transfers
      DECREMENT avail AND needed BY move_qty
      ADVANCE pointers when 0
    ENDWHILE
    RECORD remaining deficits as unmet_shortages
  ENDFOR
  PRINT transfers, unmet_shortages
END
```

## 7. Python Source Code
- Source File: [`inventory_matrix_reconciliation.py`](./inventory_matrix_reconciliation.py)
- Uses only nested lists, nested loops, `while` matching, conditionals, tuples, and tuple unpacking.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `Laptops` (`WH-North: +10`, `WH-South: -7`, `WH-East: -3`) | Transfer `7` to `WH-South`, `3` to `WH-East`; 0 unmet | Moved `7` (`WH-North -> WH-South`) and `3` (`WH-North -> WH-East`) | Pass |
| TC-02 | `Monitors` (`WH-North: -10`, `WH-South: +10`, `WH-East: -6`) | Transfer `10` (`WH-South -> WH-North`); `WH-East` unmet `6` | Moved `10` (`WH-South -> WH-North`); `WH-East` short `6` | Pass |
| TC-03 | `Keyboards` (`WH-North: +10`, `WH-South: -10`, `WH-East: 0`) | Transfer `10` (`WH-North -> WH-South`); `WH-East` balanced | Moved `10` (`WH-North -> WH-South`); `WH-East BALANCED` | Pass |
| TC-04 | Custom 2x2 matrix | Variances and internal transfer computed | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Using nested lists for multi-warehouse inventory matrices and tuple unpacking for transfer plans produces an exact, transparent reconciliation workflow without relying on external libraries or dictionaries.
