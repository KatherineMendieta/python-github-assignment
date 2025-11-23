print("Welcome to the Savings Goal Tracker!")

#Ask the user for their savings information
goal= input("What is your total savings goal in dollars")
current= input("How much have you already saved?")
monthly= input("How much do you plan to save each month?")

#Convert the input into numbers with basic error handling
try:
    goal= float(goal)
    current= float(current)
    monthly= float(monthly)
except ValueError:
    print("Please eneter valid numbers using digits only (example: 1500 or 1500.50).")
    exit()

#Perform calculations
remaining= goal - current
percent_complete= (current/goal) * 100
months_needed= remaining/monthly

#Display the results clearly for the user 
print("\n----- Savings Summary -----")
print(f"Savings goal: ${goal:,.2f}")
print(f"Current Savings: ${current:,.2f}")
print(f"You are {percent_complete:.1f}% of the way to your goal.")
print(f"You still need ${remaining:,.2f} to reach your goal.")
print(f"At ${monthly:,.2f} per month, you will reach your goal in about {months_needed:.1f} months.")
