# Case Study 50: Tuple-Based Route Distance Analysis

## 1. Problem Statement
Store geographical waypoint coordinates as tuples, calculate Euclidean distances between successive waypoints using a supplied formula, compute total and direct route metrics, and identify the longest and shortest route segments.

## 2. Objectives
- Represent a delivery route as an immutable tuple of `(point_name, x, y)` coordinate tuples.
- Unpack successive coordinate tuples to calculate segment distances using `((x2 - x1)^2 + (y2 - y1)^2)^0.5`.
- Store segment summaries as `(from_point, to_point, distance)` tuples.
- Determine total route distance, direct start-to-end distance, average segment length, longest segment, and shortest segment.
- Validate routes with fewer than 2 waypoints.

## 3. Assumptions
- Coordinates `(x, y)` represent 2D planar coordinates in consistent distance units.
- A valid route must contain at least `2` waypoints (`>= 1` segment).
- Square root is computed via the `** 0.5` exponentiation operator without importing external math modules.

## 4. Algorithm
1. Start and read `route_points` as a tuple of `(point_name, x, y)` tuples.
2. Validate `len(route_points) >= 2`; if fewer, print a validation error and stop processing that route.
3. Initialize `segments = []` and `total_distance = 0.0`.
4. Loop `i` from `0` to `len(route_points) - 2`:
   - Unpack `name1, x1, y1 = route_points[i]` and `name2, x2, y2 = route_points[i + 1]`.
   - Compute `dist = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** 0.5`.
   - Add `dist` to `total_distance` and append `(name1, name2, dist)` to `segments`.
5. Initialize longest and shortest from `segments[0]` using tuple unpacking, then loop through `segments` to find the maximum and minimum distance segments.
6. Unpack `route_points[0]` and `route_points[-1]` to compute direct start-to-end distance.
7. Print segment table and route summary metrics.
8. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read route_points tuple]
    B --> C{len route_points >= 2?}
    C -- No --> D[Print VALIDATION ERROR] --> Z([Stop])
    C -- Yes --> E[Loop i = 0 to len - 2]
    E --> F[Unpack point i and point i+1]
    F --> G[Compute Euclidean dist = dx^2 + dy^2 ^ 0.5]
    G --> H[Append from, to, dist tuple & add to total]
    H --> E
    E --> I[Scan segments to find longest & shortest]
    I --> J[Compute direct start-to-end & average]
    J --> K[Print route analysis report] --> Z
```

## 6. Pseudocode
```text
BEGIN
  READ route_points
  IF LENGTH(route_points) < 2 THEN
    PRINT "VALIDATION ERROR"
    STOP
  ENDIF
  SET total_distance = 0.0, segments = []
  FOR i = 0 TO LENGTH(route_points) - 2 DO
    UNPACK (name1, x1, y1) = route_points[i]
    UNPACK (name2, x2, y2) = route_points[i + 1]
    dist = ((x2 - x1)^2 + (y2 - y1)^2) ^ 0.5
    total_distance = total_distance + dist
    APPEND (name1, name2, dist) TO segments
  ENDFOR
  FIND longest AND shortest FROM segments
  COMPUTE avg_dist = total_distance / LENGTH(segments)
  COMPUTE direct_dist BETWEEN route_points[0] AND route_points[-1]
  PRINT segment table AND summary
END
```

## 7. Python Source Code
- Source File: [`route_distance_analysis.py`](./route_distance_analysis.py)
- Uses only tuples, tuple indexing, tuple unpacking, arithmetic operators (`** 0.5`), loops, lists, and conditionals.

## 8. Test Cases

| Test ID | Input | Expected Output | Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `(0,0) -> (3,4) -> (9,4) -> (15,12) -> (15,15)` | Segment lengths `5.00, 6.00, 10.00, 3.00`; Total `24.00`; Longest `Stop-B -> Stop-C (10.00)`; Shortest `Stop-C -> Stop-D (3.00)` | Total `24.00`, Direct `21.21`, Avg `6.00`, Longest `Stop-B -> Stop-C (10.00)`, Shortest `Stop-C -> Stop-D (3.00)` | Pass |
| TC-02 | Single waypoint `(("Hub", 2.0, 2.0),)` | `VALIDATION ERROR` (`< 2` points) | `VALIDATION ERROR: At least 2 waypoints are required` | Pass |
| TC-03 | Custom 3 points `(0,0) -> (3,4) -> (6,8)` | Segment lengths `5.00, 5.00`, Total `10.00`, Direct `10.00` | Executed cleanly with exit code `0` | Pass |

## 9. Output Screenshot
![Output Screenshot](./output_screenshot.png)

## 10. Conclusion
Representing waypoints and route segments as tuples enables clean coordinate unpacking and accurate geometric distance calculations using purely built-in Python operators and loops.
