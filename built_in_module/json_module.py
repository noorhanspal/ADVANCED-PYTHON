import json

# Python dictionary (like database record)
student = {
    "name": "Noor",
    "age": 21,
    "skills": ["Python", "Django", "SQL"],
    "is_placed": False
}

# 1. Python → JSON string
json_str = json.dumps(student, indent=4)
print("JSON String:\n", json_str)

# 2. JSON string → Python object
parsed = json.loads(json_str)
print("\nParsed back to Python dict:", parsed["name"], parsed["skills"])

# 3. Save JSON to a file
with open("student.json", "w") as f:
    json.dump(student, f, indent=4)

# 4. Read JSON from a file
with open("student.json", "r") as f:
    data = json.load(f)
    print("\nData from file:", data)
