# Case Study 50: Tuple-Based Route Distance Analysis
# Syllabus Scope: Variables, Operators, Conditionals, Loops, Lists, Tuples, Tuple Operations, Unpacking

print("=" * 72)
print("              TUPLE-BASED ROUTE DISTANCE ANALYSIS")
print("=" * 72)
print("1. Run Built-in Sample Delivery Route")
print("2. Enter Custom Route Coordinates")
choice = input("Select an option (1 or 2): ").strip()

routes = []

if choice == "1":
    # Route is a tuple of waypoint tuples: (point_name, x_coord, y_coord)
    sample_route_1 = (
        ("Depot", 0.0, 0.0),
        ("Stop-A", 3.0, 4.0),
        ("Stop-B", 9.0, 4.0),
        ("Stop-C", 15.0, 12.0),
        ("Stop-D", 15.0, 15.0)
    )
    sample_route_2 = (
        ("Hub", 2.0, 2.0),
    )  # Insufficient points check
    routes.append(("Sample Route 1: 5-Waypoint Delivery Path", sample_route_1))
    routes.append(("Sample Route 2: Single Point Validation Check", sample_route_2))
elif choice == "2":
    cnt_str = input("Enter number of waypoints in route (2-15): ").strip()
    if cnt_str.isdigit() and 2 <= int(cnt_str) <= 15:
        cnt = int(cnt_str)
        pts = []
        for i in range(cnt):
            pname = input(f"  Waypoint {i + 1} label: ").strip()
            if pname == "":
                pname = "P" + str(i + 1)
            x_str = input(f"  X coordinate for {pname}: ").strip()
            y_str = input(f"  Y coordinate for {pname}: ").strip()
            x_ok = x_str.lstrip("-").replace(".", "", 1).isdigit()
            y_ok = y_str.lstrip("-").replace(".", "", 1).isdigit()
            if x_ok and y_ok:
                pts.append((pname, float(x_str), float(y_str)))
            else:
                print("  Invalid coordinate; defaulting to (0.0, 0.0).")
                pts.append((pname, 0.0, 0.0))
        routes.append(("Custom User Route", tuple(pts)))
    else:
        print("Invalid number of waypoints (must be 2-15).")
else:
    print("Invalid option selected.")

for rt in routes:
    title, route_points = rt
    print("\n" + "-" * 72)
    print(title)
    print("-" * 72)

    if len(route_points) < 2:
        print("VALIDATION ERROR: At least 2 waypoints are required to compute route segments.")
        continue

    print(f"Total Waypoints: {len(route_points)} | Total Segments: {len(route_points) - 1}")
    print(f"{'Segment':<22} | {'From (x, y)':<16} | {'To (x, y)':<16} | {'Distance':>8}")
    print("-" * 72)

    segments = []
    total_distance = 0.0

    # Slice and iterate over successive waypoint pairs
    for i in range(len(route_points) - 1):
        name1, x1, y1 = route_points[i]
        name2, x2, y2 = route_points[i + 1]

        dx = x2 - x1
        dy = y2 - y1
        dist = ((dx * dx) + (dy * dy)) ** 0.5
        total_distance = total_distance + dist

        seg_tuple = (name1, name2, dist)
        segments.append(seg_tuple)

        seg_label = f"{name1} -> {name2}"
        from_str = f"({x1:.1f}, {y1:.1f})"
        to_str = f"({x2:.1f}, {y2:.1f})"
        print(f"{seg_label:<22} | {from_str:<16} | {to_str:<16} | {dist:>8.2f}")

    # Find longest and shortest segments by unpacking segment tuples
    long_from, long_to, long_dist = segments[0]
    short_from, short_to, short_dist = segments[0]

    for seg in segments:
        sf, st, sd = seg
        if sd > long_dist:
            long_from, long_to, long_dist = sf, st, sd
        if sd < short_dist:
            short_from, short_to, short_dist = sf, st, sd

    avg_dist = total_distance / len(segments)
    start_name, sx, sy = route_points[0]
    end_name, ex, ey = route_points[-1]
    direct_dist = (((ex - sx) ** 2) + ((ey - sy) ** 2)) ** 0.5

    print("-" * 72)
    print(f"Total Route Distance   : {total_distance:.2f} units")
    print(f"Direct Start-to-End    : {direct_dist:.2f} units ({start_name} -> {end_name})")
    print(f"Average Segment Length : {avg_dist:.2f} units")
    print(f"Longest Segment        : {long_from} -> {long_to} ({long_dist:.2f} units)")
    print(f"Shortest Segment       : {short_from} -> {short_to} ({short_dist:.2f} units)")
