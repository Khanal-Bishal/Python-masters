# Example1.py
# Goal: only use the most basic data structures and insert pdb breakpoints.
# Usage: run with "python -m pdb Example1.py"

import pdb
from collections import defaultdict, Counter

'''
Okay, let’s look at this little script. Imagine we found some old code from a classmate, 
and we don’t know what each variable really is. Instead of reading everything carefully, 
we’re just going to stop with pdb and use type() and len() to figure things out.
'''

'''
First, we start with some raw text that looks like student scores. 
Breakpoint A: we stop and check—type(raw_text) should say string, 
and len(raw_text) shows us how many characters it has. 
You can also try raw_text.splitlines()[:2] to peek (first two lines).
'''

# 0) Raw text data (imagine this was read from a file or an API)
raw_text = """
# student_id,name,course,score
1001,Alice,Math,85
1001,Alice,English,91
1002,Bob,Math,76
1002,Bob,Physics,88
1003,Carol,Math,92
1003,Carol,English,87
1003,Carol,Physics,90
""".strip()

pdb.set_trace()  # Breakpoint A: check what raw_text really is and its length

'''
Next, we split it into lines, removing comments. 
Breakpoint B: here, lines should be a list, and len(lines) tells us how many student records we actually have.
'''
# 1) Split into lines and remove comments or empty lines
lines = [ln for ln in raw_text.splitlines() if ln and not ln.startswith("#")]

pdb.set_trace()  # Breakpoint B: is lines a list? how many lines?

'''
Then we split each line by commas. Now we have records, which is a list of lists. 
Breakpoint C is where we confirm: is each element a list? does it always have 4 fields?
take the p len(records[0]) as an example, p len(records[1]) is the same.
'''

# 2) Split each line by comma into fields
records = [ln.split(",") for ln in lines]  # each record should be [id, name, course, score]

pdb.set_trace()  # Breakpoint C: confirm records structure, each element length = 4?

'''
After that, we make a cleaner version called typed_records. 
Each record is now a dictionary, with proper types: IDs and scores are integers. 
Breakpoint D: check with type(typed_records[0]), and look at the keys.
'''

# 3) Convert into dicts with proper types (id and score as int)
typed_records = []
for sid, nm, crs, sc in records:
    typed_records.append({
        "id": int(sid),
        "name": nm,
        "course": crs,
        "score": int(sc),
    })

pdb.set_trace()  # Breakpoint D: now each element should be a dict with correct keys

'''
Then we build some indexes:
scores_by_student says for each student, what courses and scores they have.
name_by_id is just mapping id → name.
courses_set collects all the different course names. At Breakpoint E, check their types: dict, defaultdict, set.
p scores_by_student, type(scores_by_student)
p name_by_id, type(name_by_id)
p courses_set, type(courses_set)
'''

# 4) Build indexes: student -> list of (course, score), student id -> name, set of courses
# defaultdict(list): 
# If I ask for a key that’s not in the dictionary, automatically create it, and give me an empty list as the default value.
scores_by_student = defaultdict(list)
name_by_id = {}
courses_set = set()

for rec in typed_records:
    scores_by_student[rec["id"]].append((rec["course"], rec["score"]))
    name_by_id[rec["id"]] = rec["name"]
    courses_set.add(rec["course"])

pdb.set_trace()  # Breakpoint E: check the three index structures

'''
Now we want a quick summary: how many courses each student took, and their average score. 
We store that as tuples in flat_summary. Breakpoint F: check it’s a list, 
look at flat_summary[0]—should be something like (1003, 'Carol', 3, 89.67).
'''
# 5) Compute a flat summary: (id, name, number_of_courses, average_score)
flat_summary = []
for sid, pairs in scores_by_student.items():
    cnt = len(pairs)
    avg = round(sum(sc for _, sc in pairs) / cnt, 2)
    flat_summary.append((sid, name_by_id[sid], cnt, avg))

flat_summary.sort(key=lambda x: x[3], reverse=True)

pdb.set_trace()  # Breakpoint F: is flat_summary a list of tuples? does length = number of students?

'''
We also count how many times each course shows up using Counter. 
Breakpoint G: type should be Counter, and len(course_counter) shows the number of unique courses.
'''

# 6) Count how many times each course appears
course_counter = Counter(rec["course"] for rec in typed_records)
pdb.set_trace()  # Breakpoint G: check Counter type, size, and top courses

'''
Finally, we make a report line for each student: something like Student 1001 (Alice) -> 
English:91, Math:85. Breakpoint H: verify it’s a list of strings, one per student.
'''
# 7) Build readable report lines for each student
report_lines = []
for sid in sorted(scores_by_student):
    pairs = sorted(scores_by_student[sid])  # sort by course name
    line = f"Student {sid} ({name_by_id[sid]}) -> " + ", ".join(f"{c}:{s}" for c, s in pairs)
    report_lines.append(line)

pdb.set_trace()  # Breakpoint H: report_lines should be a list, one line per student

# 8) Print the final results
print("\n=== SUMMARY (Top by average score) ===")
for sid, nm, cnt, avg in flat_summary:
    print(f"{sid:<4} {nm:<5} courses={cnt} avg={avg}")

print("\n=== COURSE COUNTS ===")
for course, c in course_counter.most_common():
    print(f"{course:<10} -> {c}")

print("\n=== PER-STUDENT REPORT ===")
for line in report_lines:
    print(line)

print("\n[ALL DONE]")

'''
At the end, we just print everything nicely: the summary, the course counts, and each student’s report.
'''