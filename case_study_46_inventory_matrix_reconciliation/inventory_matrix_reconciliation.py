# Case Study 46: Inventory Matrix Reconciliation
# Syllabus Scope: Variables, Conditionals, Nested Loops, Lists, Nested Lists, Tuples, Unpacking

print("=" * 72)
print("                 INVENTORY MATRIX RECONCILIATION")
print("=" * 72)
print("1. Run Built-in Sample Warehouse Matrix")
print("2. Enter Custom Warehouse Inventory Matrix")
choice = input("Select an option (1 or 2): ").strip()

cases = []

if choice == "1":
    warehouses = ["WH-North", "WH-South", "WH-East"]
    products = ["Laptops", "Monitors", "Keyboards"]
    # Current stock: rows = warehouses, cols = products
    stock_matrix = [
        [25, 10, 40],
        [8, 30, 15],
        [12, 14, 20]
    ]
    # Target stock per warehouse per product
    target_matrix = [
        [15, 20, 30],
        [15, 20, 25],
        [15, 20, 20]
    ]
    cases.append(("Sample Case: 3 Warehouses x 3 Products", warehouses, products, stock_matrix, target_matrix))
elif choice == "2":
    w_str = input("Enter number of warehouses (2-6): ").strip()
    p_str = input("Enter number of products (1-6): ").strip()
    if w_str.isdigit() and p_str.isdigit() and 2 <= int(w_str) <= 6 and 1 <= int(p_str) <= 6:
        nw = int(w_str)
        np = int(p_str)
        warehouses = []
        products = []
        for w in range(nw):
            wn = input(f"  Warehouse {w + 1} name: ").strip()
            warehouses.append(wn if wn != "" else "WH-" + str(w + 1))
        for p in range(np):
            pn = input(f"  Product {p + 1} name: ").strip()
            products.append(pn if pn != "" else "Prod-" + str(p + 1))

        stock_matrix = []
        target_matrix = []
        for w in range(nw):
            s_row = []
            t_row = []
            for p in range(np):
                sv = input(f"    Current stock of {products[p]} at {warehouses[w]}: ").strip()
                tv = input(f"    Target stock of {products[p]} at {warehouses[w]}: ").strip()
                s_row.append(int(sv) if sv.isdigit() else 0)
                t_row.append(int(tv) if tv.isdigit() else 0)
            stock_matrix.append(s_row)
            target_matrix.append(t_row)
        cases.append(("Custom Warehouse Reconciliation", warehouses, products, stock_matrix, target_matrix))
    else:
        print("Invalid warehouse or product counts.")
else:
    print("Invalid option selected.")

for c in cases:
    label, warehouses, products, stock_matrix, target_matrix = c
    nw = len(warehouses)
    np = len(products)

    print("\n" + "-" * 72)
    print(label)
    print("-" * 72)

    # Calculate variance matrix (stock - target)
    variance_matrix = []
    print(f"{'Warehouse':<12} | {'Product':<12} | {'Stock':>6} | {'Target':>6} | {'Variance':>8} | {'Status'}")
    print("-" * 72)

    for w in range(nw):
        v_row = []
        for p in range(np):
            cur = stock_matrix[w][p]
            tgt = target_matrix[w][p]
            diff = cur - tgt
            v_row.append(diff)
            if diff > 0:
                status = f"SURPLUS (+{diff})"
            elif diff < 0:
                status = f"SHORTAGE ({diff})"
            else:
                status = "BALANCED"
            print(f"{warehouses[w]:<12} | {products[p]:<12} | {cur:>6} | {tgt:>6} | {diff:>8} | {status}")
        variance_matrix.append(v_row)

    # Compute transfers per product
    transfers = []
    unmet_shortages = []

    for p in range(np):
        # Collect surplus and deficit warehouse indices for product p
        surplus_list = []
        deficit_list = []
        for w in range(nw):
            v = variance_matrix[w][p]
            if v > 0:
                surplus_list.append([w, v])
            elif v < 0:
                deficit_list.append([w, -v])

        # Greedy matching from surplus warehouses to deficit warehouses
        s_idx = 0
        d_idx = 0
        while s_idx < len(surplus_list) and d_idx < len(deficit_list):
            src_w = surplus_list[s_idx][0]
            avail = surplus_list[s_idx][1]
            dst_w = deficit_list[d_idx][0]
            needed = deficit_list[d_idx][1]

            move_qty = avail if avail < needed else needed
            if move_qty > 0:
                transfers.append((warehouses[src_w], warehouses[dst_w], products[p], move_qty))
                surplus_list[s_idx][1] = avail - move_qty
                deficit_list[d_idx][1] = needed - move_qty

            if surplus_list[s_idx][1] == 0:
                s_idx = s_idx + 1
            if deficit_list[d_idx][1] == 0:
                d_idx = d_idx + 1

        while d_idx < len(deficit_list):
            if deficit_list[d_idx][1] > 0:
                unmet_shortages.append((warehouses[deficit_list[d_idx][0]], products[p], deficit_list[d_idx][1]))
            d_idx = d_idx + 1

    print("\nRecommended Inter-Warehouse Transfers:")
    if len(transfers) > 0:
        for t in transfers:
            src_name, dst_name, prod_name, qty = t
            print(f"  -> Move {qty:>3} unit(s) of {prod_name:<10} from {src_name:<10} to {dst_name}")
    else:
        print("  No transfers possible or required.")

    print("\nRemaining Unmet Shortages (Require New Procurement):")
    if len(unmet_shortages) > 0:
        for u in unmet_shortages:
            wh_name, prod_name, rem = u
            print(f"  ! {wh_name:<10} still short by {rem} unit(s) of {prod_name}")
    else:
        print("  None. All shortages covered by internal transfers.")
