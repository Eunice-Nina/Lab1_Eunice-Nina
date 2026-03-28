import csv
import sys

csv_file = "grades.csv"

# Define expected CSV columns and common synonyms
column_synonyms = {
    "assignment": ["assignment", "assign", "task", "name"],
    "category": ["category", "group", "type"],
    "grade": ["grade", "score", "mark"],
    "weight": ["weight", "wt"]
}

# Step 1: Read CSV safely
try:
    with open(csv_file, newline='') as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            print("grades.csv is empty. Nothing to process.")
            sys.exit(1)

        # Normalize headers: remove spaces, parentheses, lowercase
        headers_map = {}
        for h in reader.fieldnames:
            clean = h.strip().lower().replace(" ", "").replace("(%","").replace(")","")
            headers_map[clean] = h  # map normalized name -> original CSV header

        # Resolve required columns using synonyms
        resolved_columns = {}
        missing = []
        for canonical, synonyms in column_synonyms.items():
            found = None
            for syn in synonyms:
                if syn in headers_map:
                    found = headers_map[syn]
                    break
            if found:
                resolved_columns[canonical] = found
            else:
                missing.append(canonical)

        if missing:
            print(f"Error: CSV missing required column(s): {', '.join(missing)}")
            sys.exit(1)

        # Read assignments
        assignments = []
        for row in reader:
            assignments.append({
                "name": row[resolved_columns["assignment"]].strip(),
                "category": row[resolved_columns["category"]].strip(),
                "grade": float(row[resolved_columns["grade"]]),
                "weight": float(row[resolved_columns["weight"]])
            })

except FileNotFoundError:
    print("Error: grades.csv not found.")
    sys.exit(1)
except Exception as e:
    print(f"Error reading CSV: {e}")
    sys.exit(1)

if not assignments:
    print("No assignments found.")
    sys.exit(1)

# The rest of your logic: validation, GPA, status, resubmission
# ----- Validation -----
# Grade Validation: scores must be between 0 and 100.
bad_grades = [a for a in assignments if a["grade"] < 0 or a["grade"] > 100]
if bad_grades:
    names = ", ".join(a["name"] for a in bad_grades)
    print(f"Error: grade out of range (0-100) for: {names}")
    sys.exit(1)

# Weight Validation: overall must total 100 and split 60/40 for formative/summative.
total_weight = sum(a["weight"] for a in assignments)
formative_weight = sum(
    a["weight"]
    for a in assignments
    if a["category"].strip().lower() == "formative"
)
summative_weight = sum(
    a["weight"]
    for a in assignments
    if a["category"].strip().lower() == "summative"
)

if abs(total_weight - 100) > 1e-6:
    print(f"Error: total weight must equal 100 (found {total_weight}).")
    sys.exit(1)

if abs(formative_weight - 60) > 1e-6 or abs(summative_weight - 40) > 1e-6:
    print(
        f"Error: weights must split 60/40 (found formative={formative_weight}, summative={summative_weight})."
    )
    sys.exit(1)

# GPA Calculation: weighted average mapped to 5.0 scale.
weighted_total = sum(a["grade"] * a["weight"] / 100.0 for a in assignments)
gpa = (weighted_total / 100.0) * 5.0

# Final decision: must be >= 50 in both formative and summative categories.
formative_total = sum(
    a["grade"] * a["weight"] / 100.0
    for a in assignments
    if a["category"].strip().lower() == "formative"
)
summative_total = sum(
    a["grade"] * a["weight"] / 100.0
    for a in assignments
    if a["category"].strip().lower() == "summative"
)

status = "PASSED" if formative_total >= 50 and summative_total >= 50 else "FAILED"

# Resubmission logic: failed formative assignments with the highest weight.
failed_formatives = [
    a
    for a in assignments
    if a["category"].strip().lower() == "formative" and a["grade"] < 50
]
resubmit = []
if failed_formatives:
    max_weight = max(a["weight"] for a in failed_formatives)
    resubmit = [
        a["name"]
        for a in failed_formatives
        if abs(a["weight"] - max_weight) < 1e-6
    ]

# Output results.
print(f"Weighted total: {weighted_total:.2f}%")
print(f"GPA: {gpa:.3f}")
print(f"Status: {status}")
if resubmit:
    print("Available for resubmission:", ", ".join(resubmit))