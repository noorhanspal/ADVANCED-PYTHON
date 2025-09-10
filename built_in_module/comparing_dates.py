from datetime import datetime

deadline = datetime(2025, 9, 15)   # fixed date
today = datetime.now()

if today > deadline:
    print("Deadline Passed")
else:
    print("Still Time Left")
