# Simple filename check demo using count(), startswith(), endswith()

# ---- Input (you can change this value to test) ----
filename = "report_2025_final.txt"

# 1) Count how many times ".txt" appears in the filename
txt_count = filename.count(".txt")

# 2) Check if the filename starts with "report"
starts_with_report = filename.startswith("report")

# 3) Check if the filename ends with ".pdf"
ends_with_pdf = filename.endswith(".pdf")

# ---- Print results ----
print("Filename:", filename)
print("Count of '.txt':", txt_count)
print("Starts with 'report'?", starts_with_report)
print("Ends with '.pdf'?", ends_with_pdf)

# (Optional) Show how start/end slicing works in count/startswith/endswith
# Example: only check the last 8 characters for ".txt"
last8_txt_count = filename.count(".txt", len(filename) - 8, len(filename))
print("Count of '.txt' in the last 8 chars:", last8_txt_count)

# Example: check if the first 6 characters are "report"
first6_is_report = filename.startswith("report", 0, 6)
print("First 6 chars are 'report'?", first6_is_report)
