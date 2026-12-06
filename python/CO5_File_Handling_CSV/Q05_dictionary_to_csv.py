# Q5. Write a dictionary to a CSV file, then read and display its content.

import csv

data = {"Name": "Anjali", "Age": 22, "Course": "MCA"}

with open("student.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(data.keys())
    writer.writerow(data.values())

with open("student.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
