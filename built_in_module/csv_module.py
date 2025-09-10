import csv

# 1. Writing data to CSV
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    # header row
    writer.writerow(["Name", "Age", "Course"])
    # data rows
    writer.writerow(["Noor", 21, "Python"])
    writer.writerow(["Aman", 22, "Java"])
    writer.writerow(["Simran", 20, "C++"])

print("✅ Data written to students.csv")

# 2. Reading data from CSV
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    print("\nReading CSV data:")
    for row in reader:
        print(row)

# 3. Using DictWriter
with open("students_dict.csv", "w", newline="") as file:
    fieldnames = ["Name", "Age", "Course"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Name": "Noor", "Age": 21, "Course": "Python"})
    writer.writerow({"Name": "Aman", "Age": 22, "Course": "Java"})

# 4. Using DictReader
with open("students_dict.csv", "r") as file:
    reader = csv.DictReader(file)
    print("\nReading with DictReader:")
    for row in reader:
        print(row["Name"], "is enrolled in", row["Course"])
