"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 4
Question Number: 4.2
Title: Structured Data ETL Pipeline (CSV to JSON, XML & HTML)
"""

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

CSV_FILE = "student_records.csv"

SAMPLE_RECORDS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "88", "Active"],
    ["102", "Riya", "ECE", "76", "Active"],
    ["103", "Kabir", "CSE", "92", "Active"],
    ["104", "Meera", "IT", "67", "Inactive"],
    ["105", "Ishaan", "ECE", "81", "Active"],
    ["106", "Anaya", "CSE", "59", "Active"],
    ["107", "Vivaan", "IT", "95", "Active"],
    ["108", "Diya", "ECE", "72", "Inactive"],
    ["109", "Arjun", "CSE", "84", "Active"],
    ["110", "Sara", "IT", "90", "Active"],
    ["111", "Dev", "ECE", "63", "Active"],
]

def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(SAMPLE_RECORDS)

def main():
    create_csv()
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    for row in records:
        row["Score"] = float(row["Score"])

    scores = [row["Score"] for row in records]
    groups = {}
    for row in records:
        groups.setdefault(row["Branch"], []).append(row["Score"])

    print("SUMMARY STATISTICS")
    print(f"Count: {len(scores)} | Mean: {statistics.mean(scores):.2f} | "
          f"Min: {min(scores):.2f} | Max: {max(scores):.2f}")
    for branch, values in groups.items():
        print(f"{branch}: count={len(values)}, mean={statistics.mean(values):.2f}, "
              f"min={min(values):.2f}, max={max(values):.2f}")

    threshold = 70
    cleaned = [row for row in records if row["Score"] >= threshold]
    with open("cleaned_students.json", "w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

    headers = ["ID", "Name", "Branch", "Score", "Status"]
    html_rows = []
    for row in cleaned:
        html_rows.append("<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>")
    html_doc = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student ETL Report</title>
<style>
body{font-family:Arial;margin:30px;background:#f4f6f8}
table{border-collapse:collapse;width:100%;background:white}
th,td{border:1px solid #ccc;padding:10px;text-align:left}
th{background:#24476b;color:white} tr:nth-child(even){background:#edf2f7}
</style></head><body><h1>Cleaned Student Records</h1>
<p>Threshold: Score ≥ 70</p><table><tr>""" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>" + "".join(html_rows) + "</table></body></html>"
    with open("student_report.html", "w", encoding="utf-8") as file:
        file.write(html_doc)

    print(f"\nFiltered records (score >= {threshold}): {len(cleaned)}")
    print("Created student_records.csv, cleaned_students.json, cleaned_students.xml and student_report.html")

if __name__ == "__main__":
    main()
