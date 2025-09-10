from datetime import datetime, timedelta

today = datetime.now()
print("Today:", today)

# Add 7 days
future_date = today + timedelta(days=7)
print("After 7 days:", future_date)

# Subtract 30 days
past_date = today - timedelta(days=30)
print("30 days ago:", past_date)
