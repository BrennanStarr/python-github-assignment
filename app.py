# Study Time Tracker
# This program estimates your weekly study hours based on your daily input.
# It demonstrates user input, calculation, formatted output, and error handling.

# Welcome message
print("Welcome to my Python program!")

# Ask user for study hours
hours = input("How many hours did you study today? ")

# Try to convert input and calculate weekly hours
try:
	hours = float(hours)
	weekly_hours = hours * 7
	# Display result
	print(f"You are on track to study {weekly_hours} hours this week.")
except ValueError:
	print("Please enter a valid number.")
	exit()
