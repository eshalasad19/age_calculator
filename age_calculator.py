from datetime import datetime, date

# Step 1: Take input from the user in format dd-mm-yyyy
birthdate_str = input("Enter your birthdate (dd-mm-yyyy): ")

# Step 2: Convert the string into a date object
birthdate = datetime.strptime(birthdate_str, "%d-%m-%Y").date()

# Step 3: Get today's date
today = date.today()

# Step 4: Find the difference (in days) between today and the birthdate
difference = today - birthdate
total_days = difference.days

# Step 5: Break the total days into years, months, and days (approximate)
years = total_days // 365          # 1 year = 365 days
remaining_days = total_days % 365
months = remaining_days // 30      # 1 month = 30 days
days = remaining_days % 30

# Step 6: Print the result
print(f"You are {years} years, {months} months and {days} days old.")
