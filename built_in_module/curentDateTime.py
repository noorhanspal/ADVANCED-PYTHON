from datetime import datetime

# current date and time
now = datetime.now()
print("Current Date & Time:", now)

# only date
print("Date:", now.date())

# only time
print("Time:", now.time())

# Format using strftime
print("Formatted Date:", now.strftime("%d-%m-%Y"))
print("Formatted Time:", now.strftime("%H:%M:%S"))
print("Day Name:", now.strftime("%A"))
