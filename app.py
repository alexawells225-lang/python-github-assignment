# Study Time Tracker
# This program asks the user how many hours they studied today,
# calculates their projected weekly hours, and displays the result.

print("Welcome to my Python program!")

# Ask user for input
try:
    hours = input("How many hours did you study today? ")
except KeyboardInterrupt:
    print("\nProgram cancelled by user.")
    exit() # <-- Make sure we exit here

# Convert to float and handle non-number input
try:
    hours = float(hours)
except ValueError:
    print("\nPlease enter a valid number.")
    exit()

# Perform calculation
weekly_hours = hours * 7

# Display final result
print(f"You are on track to study {weekly_hours} hours this week.")
