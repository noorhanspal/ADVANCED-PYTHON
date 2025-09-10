from collections import Counter, namedtuple, deque, defaultdict, OrderedDict

# ----------------------------
# 1. Counter -> Count books issued
# ----------------------------
books_issued = ["Python", "Java", "Python", "C++", "Python", "Java"]

book_counter = Counter(books_issued)
print("Books Issued Count:", book_counter)
print("Most Common Book:", book_counter.most_common(1))  # [('Python', 3)]

# ----------------------------
# 2. namedtuple -> Store student info
# ----------------------------
Student = namedtuple("Student", ["name", "age", "id"])
s1 = Student("Ravi", 21, "S101")
s2 = Student("Anu", 20, "S102")
print("\nStudent Records:")
print(s1)
print(s2)

# ----------------------------
# 3. deque -> Manage library queue
# ----------------------------
queue = deque(["Ravi", "Anu", "Kiran"])
print("\nInitial Queue:", queue)

queue.append("Mohan")       # New student joins at end
queue.appendleft("Priya")   # Student joins at front
print("After Adding:", queue)

queue.pop()    # Last student leaves
queue.popleft()  # First student leaves
print("After Removing:", queue)

# ----------------------------
# 4. defaultdict -> Store subjects for students
# ----------------------------
subjects = defaultdict(list)
subjects["Ravi"].append("Math")
subjects["Ravi"].append("Science")
subjects["Anu"].append("English")

print("\nSubjects by Students:")
for student, subs in subjects.items():
    print(student, "->", subs)

# ----------------------------
# 5. OrderedDict -> Maintain order of issued books
# ----------------------------
issued_books = OrderedDict()
issued_books["Book1"] = "Python"
issued_books["Book2"] = "Java"
issued_books["Book3"] = "C++"
issued_books["Book4"] = "Python"

print("\nIssued Books in Order:")
for key, value in issued_books.items():
    print(key, ":", value)

# Update a book entry (order remains same)
issued_books["Book2"] = "GoLang"
print("\nAfter Updating Book2:", issued_books)
