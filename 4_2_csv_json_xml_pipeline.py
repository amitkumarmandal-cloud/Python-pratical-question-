# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

records = [
    {"ID": 1, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "ME", "Score": 55, "Status": "Pass"},
    {"ID": 5, "Name": "Arjun", "Branch": "ECE", "Score": 34, "Status": "Fail"},
    {"ID": 6, "Name": "Isha", "Branch": "CSE", "Score": 82, "Status": "Pass"},
    {"ID": 7, "Name": "Vivaan", "Branch": "ME", "Score": 67, "Status": "Pass"},
    {"ID": 8, "Name": "Anaya", "Branch": "ECE", "Score": 93, "Status": "Pass"},
    {"ID": 9, "Name": "Reyansh", "Branch": "CSE", "Score": 48, "Status": "Pass"},
    {"ID": 10, "Name": "Sara", "Branch": "ME", "Score": 72, "Status": "Pass"}
]
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in data]
group_scores = defaultdict(list)
for row in data:
    group_scores[row["Branch"]].append(row["Score"])

print("Overall mean:", round(mean(scores), 2))
print("Minimum:", min(scores), "| Maximum:", max(scores), "| Count:", len(scores))
print("Branch-wise summary:")
for branch, values in group_scores.items():
    print(branch, "mean:", round(mean(values), 2),
          "min:", min(values), "max:", max(values), "count:", len(values))

# Keep students scoring at least 60.
cleaned = [row for row in data if row["Score"] >= 60]
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{row[key]}</td>" for key in fields) + "</tr>"
    for row in cleaned
)
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #888;padding:8px;text-align:left}}
th{{background:#dce8f5}}tr:nth-child(even){{background:#f2f2f2}}</style></head>
<body><h1>Students Scoring 60 or Above</h1>
<table><tr>{''.join(f'<th>{key}</th>' for key in fields)}</tr>{html_rows}</table>
</body></html>"""
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nExported {len(cleaned)} qualifying records to JSON, XML and HTML.")
