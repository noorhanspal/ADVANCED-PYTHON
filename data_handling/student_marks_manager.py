import csv
import os

FILE_NAME = "students_marks.csv"

def add_student(name, marks):
    """Naya student ka marks add kare aur CSV me save kare."""
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        # Agar file pehli baar ban rahi hai to header likho
        if not file_exists:
            writer.writerow(["Name", "Marks"])
        writer.writerow([name, marks])
    print(f"✅ Student '{name}' added successfully!")

def display_students():
    """CSV file se data read karke display kare."""
    if not os.path.exists(FILE_NAME):
        print("❌ No records found. Please add some students first.")
        return

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Header skip kare
        print("\n📋 Student Marks:")
        for row in reader:
            print(f"Name: {row[0]}, Marks: {row[1]}")

def calculate_average():
    """Average marks calculate kare."""
    if not os.path.exists(FILE_NAME):
        print("❌ No records to calculate average.")
        return

    total = 0
    count = 0
    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += float(row[1])
            count += 1
    if count > 0:
        print(f"📊 Average Marks: {total / count:.2f}")
    else:
        print("❌ No student data found.")

# --- Program Execution ---
while True:
    print("\n1️⃣ Add Student\n2️⃣ View All Students\n3️⃣ Calculate Average Marks\n4️⃣ Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))
        add_student(name, marks)

    elif choice == "2":
        display_students()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        print("👋 Exiting program...")
        break

    else:
        print("❌ Invalid choice. Please try again!")
