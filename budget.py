allowance=float(input("Enter your allowance: "))
meal=float(input("Enter your meal expenses: "))
transport=float(input("Enter your transport expenses: "))
pre=float(input("Enter your pre expenses, bills, etc: "))
gym=float(input("Enter your gym expenses: "))
invest=float(input("Enter your investment expenses: "))
parents=float(input("Enter your parents expenses: "))
total_expenses=meal+transport+pre+gym+invest+parents
balance=allowance-total_expenses
if balance < 0:
    print("You have overspent by: ", -balance)
else:
    print("Remaining balance: ", balance)
print("Your total expenses are: ", total_expenses)
print("Your balance is: ", balance)