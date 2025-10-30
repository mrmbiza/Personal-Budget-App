print("===Personal Monthly Budgeting App===")

year = input("Enter year (e.g. 2022): ")
month = input("Enter month (e.g. 12): ")

income = float(input("Enter your income for this month: "))

expenses = list()

print("\nYou can now add your expenses.")
print('Type "done" when you are finished adding expenses.')

while True:
    description = input("\nExpense description (or 'done'): ")

    if description.lower() == 'done':
        break

    amount = float(input(f"Amount for {description}: R "))

    # Creating a dictionary for this expense
    expense = {
        'description': description,
        'amount': amount
    }

    # Adding the dictionary to the expenses list
    expenses.append(expense)

# Calculating the total
total_expenses = 0
for expense in expenses:
    total_expenses += expense['amount']

# Calculating the balance
balance = income - total_expenses

print(f"\nBUDGET SUMMARY For {month}/{year}")
print(f"\nIncome: R {income:.2f}")
print("\nExpenses:")

for expense in expenses:
    print(f"- {expense['description']}: R {expense['amount']:.2f}")

print("-" * 30)

# Print total expenses
print(f"Total Expenses: R {total_expenses:.2f}")

# Print the Balance
print(f"\nYour Balance is: R {balance:.2f}")

