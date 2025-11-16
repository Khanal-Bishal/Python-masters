'''
1 Extract status codes as a list of integers → statuses.

2 ilter error paths: all entries where status >= 400 → paths_error.

3 Convert all levels to lowercase → levels_lower.

4 Extract latencies (milliseconds) as integers → latencies_ms.

5 Get slow request paths: where latency >= 50ms → slow_paths.

6 Find unique IPs (preserving first-seen order) → unique_ips.

7 Build summary dictionaries for each log:
{"level":..., "status":..., "path":..., "ok": status<400} → summaries.

8 Count error occurrences per IP → ip_err_counts, a list of (ip, count) pairs (only include IPs with count > 0).

Hint: You can call .split() multiple times; latency fields look like "123ms".
'''

logs = [
    "2025-10-14 12:01:02 INFO  200  /api/v1/items  123ms  10.0.0.8",
    "2025-10-14 12:01:03 WARN  404  /api/v1/items/42  7ms   10.0.0.9",
    "2025-10-14 12:01:05 ERROR 500  /api/v1/users    45ms  10.0.0.8",
    "2025-10-14 12:01:07 INFO  200  /static/app.js  3ms   10.0.0.10",
    "2025-10-14 12:01:09 ERROR 503  /api/v1/items   210ms  10.0.0.11",
    "2025-10-14 12:01:11 INFO  204  /api/v1/ping    1ms   10.0.0.9",
]

# Normalize whitespace and split each line into parts
norm = [" ".join(s.split()) for s in logs]
# [time, time2, LEVEL, status, path, latency, ip]
parts = [s.split(" ") for s in norm]

# 1) statuses: list of ints
statuses = [int(p[3]) for p in parts]

# 2) paths_error: status >= 400
paths_error = [p[4] for p in parts if int(p[3]) >= 400]

# 3) levels_lower
levels_lower = [p[2].lower() for p in parts]

# 4) latencies_ms: strip 'ms' and convert to int
latencies_ms = [int(p[5].removesuffix("ms")) for p in parts]

# 5) slow_paths: latency >= 50
slow_paths = [p[4] for p in parts if int(p[5].removesuffix("ms")) >= 50]

# 6) unique_ips: preserve first appearance order
seen = set()
unique_ips = [p[6] for p in parts if (p[6] not in seen and not seen.add(p[6]))]

# 7) summaries: list of dicts
summaries = [
    {
        "level": p[2],
        "status": int(p[3]),
        "path": p[4],
        "ok": int(p[3]) < 400
    }
    for p in parts
]

# 8) ip_err_counts: list of (ip, count) tuples for IPs with count>0
ip_err_counts = [
    (ip, sum(1 for p in parts if p[6] == ip and int(p[3]) >= 400))
    for ip in unique_ips
    if sum(1 for p in parts if p[6] == ip and int(p[3]) >= 400) > 0
]

# Print for checking
print("statuses     =", statuses)
print("paths_error  =", paths_error)
print("levels_lower =", levels_lower)
print("latencies_ms =", latencies_ms)
print("slow_paths   =", slow_paths)
print("unique_ips   =", unique_ips)
print("summaries[0] =", summaries[0])
print("ip_err_counts=", ip_err_counts)
