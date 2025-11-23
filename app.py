#Savings Goal Tracker
#This program helps the user estimate how long it will take 
#to reach their savings goal based on:
#   -total goal amount
#   -current savings
#   -monthly contribution amount

#Print welcome message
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

    #Basic validation checks 
    if goal <= 0:
        print("Your savings goal must be greater than 0.")
        exit()
    if monthly <= 0:
        print("Your monthly savings amount must be greater than 0.")
        exit()
    if current < 0: 
        print("Your current savings cannot be negative.")
        exit()

#Calculate the remaining amount
remaining= goal - current

#Ensure no negative remaining if goal is already met
if remaining <= 0:
    remaining= 0

#Calculate the percent of goal completed
percent_complete= (current/goal) * 100

#Calculate months needed if still saving
if remaining > 0:
    months_needed= remaining/monthly
else:
    months_needed= 0

#Display the results clearly for the user 
print("\n----- Savings Summary -----")
print(f"Savings goal: ${goal:,.2f}")
print(f"Current Savings: ${current:,.2f}")
print(f"You are {percent_complete:.1f}% of the way to your goal.")
if remaining == 0:
    print ("Congratulations! You have already reached your savings goal.")
else:
    print(f"You still need ${remaining:,.2f} to reach your goal.")
    print(f"At ${monthly:,.2f} per month, you will reach your goal in about {months_needed:.1} months.")


