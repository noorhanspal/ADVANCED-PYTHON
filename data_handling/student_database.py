import json
import os

FILE_NAME = "students.json"

def load_data():
    """Agar file hai to data load kare, warna empty list return kare."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_data(data):
    """Students ka data JSON file me save kare."""
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_student(name, age, skills):
    """Naya student add kare."""
    students = load_data()
    students.append({
        "name": name,
        "age": age,
        "skills": skills
    })
    save_data(students)
    print(f"✅ Student '{name}' added successfully!")

def display_students():
    """Students ka data display kare."""
    students = load_data()
    if not students:
        print("❌ No students found.")
        return
    print("\n📋 Student Database:")
    for s in students:
        print(f"Name: {s['name']}, Age: {s['age']}, Skills: {', '.join(s['skills'])}")

# --- Program Execution ---
while True:
    print("\n1️⃣ Add Student\n2️⃣ View All Students\n3️⃣ Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        skills = input("Enter skills (comma separated): ").split(",")
        skills = [skill.strip() for skill in skills]
        add_student(name, age, skills)

    elif choice == "2":
        display_students()

    elif choice == "3":
        print("👋 Exiting program...")
        break

    else:
        print("❌ Invalid choice. Try again!")
