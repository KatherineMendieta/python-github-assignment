print("Welcome to the Savings Goal Tracker!")

#Ask the user for their savings information
goal= input("What is your total savings goal in dollars")
current= input("How much have you already saved?")
monthly= input("How much do you plan to save each month?")

#Convert the input into numbers
goal= float(goal)
current= float(current)
monthly= float(monthly)

#Perform calculations
remaining= goal - current
percent_complete= (current/goal) * 100
months_needed= remaining/monthly
