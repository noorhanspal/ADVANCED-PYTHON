import re

text = "My email is noor123@gmail.com and my number is 9876543210."

# 1. Search for email pattern
email = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
print("Found Email:", email.group())

# 2. Find all numbers
numbers = re.findall(r"\d+", text)
print("Numbers:", numbers)

# 3. Replace numbers with ***
masked = re.sub(r"\d+", "***", text)
print("Masked:", masked)

# 4. Check if string starts with "My"
print("Starts with My?", bool(re.match(r"^My", text)))
