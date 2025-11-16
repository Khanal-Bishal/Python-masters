raw_path = "/data//projects/tmp/Alpha/./images/../docs/draft"
extra_tail = ["v2", "final"]
filename = "report.pdf"

# 1) Split into parts, filter out empty strings
parts = raw_path.split("/")
parts = list(filter(lambda x: x != "", parts))
print("1) parts:", parts)

# 2) Remove 'tmp' once
if "tmp" in parts:
    # --->Code<---
    parts = list(filter(lambda x: x != "tmp", parts))
    print("2) rm tmp", parts)

# 3) Resolve '.' and '..' using pop()
i = 0
while i < len(parts):
    if parts[i] == ".":
        parts.pop(i)
        # --->Code<---
        continue
    if parts[i] == "..":
        # --->Code<---
        parts.pop(i)
        if i - 1 >= 0:
            parts.pop(i-1)
            # --->Code<---
            continue
            i -= 1
        # --->Code<---
    i += 1
print("3) resolved . & ..:", parts)


# 4) Normalize 'Projects' folder
if "projects" in parts:
    # --->Code<---
    idx = parts.index("projects")
    parts[idx] = "Projects"
elif "Projects" not in parts:
    if "data" in parts:
        # --->Code<---
        parts.insert(0, "Projects")
    else:
        parts.insert(0, "Projects")
print("4) ensure 'Projects':", parts)


# 5) Ensure 'Alpha' follows 'Projects'
if "Alpha" in parts and "Projects" in parts:
    p_idx = parts.index("Projects")
    a_idx = parts.index("Alpha")
    if a_idx != p_idx + 1:
        alpha = parts.pop(a_idx)
        parts.insert()
print("5) project position:", parts)


# 6) Sort and extend with tail labels
# --->Code<---
parts.sort()
parts.extend(extra_tail)
print("6) add tail (sorted):", parts)

# 7) Append filename
# --->Code<---

parts.append(filename)
print("7) append filename:", parts)

# 8) Create breadcrumb (leaf -> root)
crumbs = parts[:]
# --->Code<---
parts.reverse()
print("8) breadcrumbs (leaf->root):", " > ".join(crumbs))

# 9) Join to form final normalized path
normalized_path = "/" + "/".join(parts)
print("9) normalized:", normalized_path)

# 10) Clear list
# --->Code<---
parts.clear()
print("10) cleared parts:", parts)
