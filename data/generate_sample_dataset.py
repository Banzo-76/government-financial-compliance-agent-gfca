import csv
from pathlib import Path

rows = [
    ["Health", "District Health Services", "Overtime", 1200000, 1380000, "Q4"],
    ["Education", "Public Ordinary Schools", "Own Transport Claims", 900000, 860000, "Q4"],
    ["Police Roads and Transport", "Transport Operations", "Fleet Kilometres", 750000, 825000, "Q4"],
    ["Social Development", "Social Welfare Services", "Catering", 200000, 160000, "Q4"],
    ["Agriculture", "Farmer Support", "Consultants", 350000, 420000, "Q4"],
    ["Public Works", "Property Management", "Accommodation", 500000, 490000, "Q4"],
]

path = Path("sample_government_expenditure.csv")
with path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Department", "Programme", "Item", "Current_Budget", "Expenditure", "Quarter"])
    writer.writerows(rows)
print(f"Generated {path}")
