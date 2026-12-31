# title for program
print("                            ")
print("--- CASH FLOW CALCULATOR ---")
print("                            ")

# gets a number from the user, asking again until it is valid
def get_positive_number(prompt, number_type):
    while True:
        try:
            value = number_type(input(prompt))
        except ValueError:
            print("INVALID INPUT! PLEASE ENTER A NUMBER (NO LETTERS, '$' OR ',')! ")
            continue

        if value <= 0:
            print("INVALID INPUT! YOU MUST ENTER A POSITIVE NUMBER GREATER THAN ZERO! ")
            continue

        return value

# variables for first part of the program
years = get_positive_number("Enter number of years: ", int)
amount_of_cash = get_positive_number("Enter amount of cash in USD (DO NOT INCLUDE '$' or ','  IN THE NUMBER): ", float)
yearly_income = get_positive_number("Enter yearly income in USD (DO NOT INCLUDE '$' or ','  IN THE NUMBER): ", float)
yearly_expenses = get_positive_number("Enter yearly expenses in USD (DO NOT INCLUDE '$' or ','  IN THE NUMBER): ", float)

# more crucial variables
balance = amount_of_cash
results = []
total_income = 0
total_expenses = 0

# calculates each year and saves the results
for year in range(1, years + 1):
    net_cash_flow = yearly_income - yearly_expenses
    balance = balance + net_cash_flow
    total_income += yearly_income
    total_expenses += yearly_expenses

    results.append((year, yearly_income, yearly_expenses, net_cash_flow, balance))


# prints out the summary for each year
print("        ")
for year, yearly_income, yearly_expense, net_cash_flow, balance in results:
    print("Year: ", year)
    print("Yearly income: ", yearly_income)
    print("Yearly expenses: ", yearly_expense)
    print("Net cash flow: ", net_cash_flow)
    print("Balance: ", balance)
    print("        ")

# prints out the totals
print("        ")
print("Total income: ", total_income)
print("Total expenses: ", total_expenses)
print("Total net cash flow: ", total_income - total_expenses)
print("Final Balance: ", balance)
print("        ")
# end of program