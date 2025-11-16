# ---- Problem ----
# Given a string as a filename, it may contain the following “non-standard” cases:
# 1) Starts with "Report" or "REPORT" instead of lowercase "report"
# 2) Year is not 2025 (for example, 2024)
# 3) Extension is not lowercase .txt (e.g. .TXT or .pdf)
# 4) Missing the 'final' part or using inconsistent casing
# Please normalize it into: report_2025_final.txt
#
# Requirement: Use both split() and replace() in your implementation.

# ---- Sample inputs (you can add more to test) ----
import pdb

filenames = [
    "report_2025_final.txt",
    "Report_2024_final.TXT",
    "REPORT_final_2025.pdf",
    "Report_2025.txt",
    "report_2025_FINAL.PDF",
    "Report-final-2024.txt",
    "report.final.2025.TXT",
    "report2024final.txt",
    "Report 2025 Final.txt",
    "rePort_2025_draft.txt",
]

def normalize_filename(filename: str) -> str:
    # 1) Replace common separators with underscore (using replace)
    #    Replace spaces and dashes with underscores to simplify split('_')
    unified = (
        filename
        .replace(" ", "_")
        .replace("-", "_")
    )

    # 2) Split extension part (using split), take the last '.' as delimiter
    #    If no '.', treat it as no extension
    name_part, ext_part = unified, ""
    if "." in unified:
        pieces = unified.split(".")          # Example: ["report_2025_final", "txt"]
        name_part = ".".join(pieces[:-1])    # Merge everything except last as name
        ext_part = pieces[-1]                # Last part as extension

    # 3) Normalize extension to lowercase txt
    ext_part = "txt"

    # 4) Fix prefix Report/REPORT → report (using replace)
    #    Only replace the first part, avoid changing other words
    segments = [seg for seg in name_part.split("_") if seg]  # Remove empty parts

    if segments:
        segments[0] = segments[0].replace("Report", "report").replace("REPORT", "report")

    # 5) If not starting with 'report', force it
    if not segments or segments[0].lower() != "report":
        segments = ["report"] + segments[1:] if len(segments) >= 2 else ["report"]

    # 6) Ensure year is 2025:
    #    Find first 4-digit number, replace with 2025 (using replace)
    year_fixed = False
    for i, seg in enumerate(segments):
        if seg.isdigit() and len(seg) == 4:
            segments[i] = seg.replace(seg, "2025")
            year_fixed = True
            break
    if not year_fixed:
        # If no year exists, insert '2025' after 'report'
        segments.insert(1, "2025")

    # 7) Normalize 'final': unify case, add if missing
    has_final = False
    for i, seg in enumerate(segments):
        if seg.lower() == "final":
            segments[i] = "final"
            has_final = True
            break
    if not has_final:
        segments.append("final")

    # 8) Always keep only the standard three parts: report_2025_final
    normalized_base = "_".join(["report", "2025", "final"])

    # 9) Rebuild final filename
    return f"{normalized_base}.{ext_part}"

# ---- Demo ----
for fn in filenames:
    print(f"{fn!r}  ->  {normalize_filename(fn)!r}")
