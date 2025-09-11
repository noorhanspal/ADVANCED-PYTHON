class Attendance:
    def __init__(self, students):
        self.students = students
        self.index = 0

    def __iter__(self):   # iterable banane ke liye
        return self

    def __next__(self):   # ek ek student ka naam nikalne ke liye
        if self.index >= len(self.students):
            raise StopIteration   # list khatam
        student = self.students[self.index]
        self.index += 1
        return student


# Students list
students = ["Noor", "Aman", "Simran", "Rohit"]

# Attendance iterator
attendance = Attendance(students)

for name in attendance:
    print("Present:", name)
