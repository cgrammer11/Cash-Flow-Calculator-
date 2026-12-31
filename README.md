# Cash Flow Calculator

A simple command-line program written in Python that calculates yearly cash flow over any number of years. Enter your starting cash, yearly income and yearly expenses, and the program shows a year-by-year summary with your net cash flow, running balance and overall totals.

## Features

- Year-by-year breakdown of income, expenses, net cash flow and ending balance
- Totals for income, expenses and net cash flow, plus the final balance
- Input validation that re-asks for a value instead of crashing when you type something invalid (letters, `$`, commas, zero or negative numbers)
- Money formatted as dollars with commas and two decimal places (for example, `$1,300.00`)

## Requirements

- Python 3.6 or newer (the program uses f-strings)
- No external libraries needed

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run the program:

```
python3 cash_flow_calculator.py
```

On Windows, you may need to use `python` instead of `python3`.

## Inputs

| Input | Type | Rule |
|-------|------|------|
| Number of years | Whole number | Must be greater than zero |
| Amount of cash | Number (USD) | Must be greater than zero |
| Yearly income | Number (USD) | Must be greater than zero |
| Yearly expenses | Number (USD) | Must be greater than zero |

Enter dollar amounts as plain numbers, without a `$` sign or commas (for example, type `5000`, not `$5,000`). Decimals such as `1250.50` are fine.

## Example

```
--- CASH FLOW CALCULATOR ---

Enter number of years: 2
Enter amount of cash in USD (DO NOT INCLUDE '$' or ',' IN THE NUMBER): 1000
Enter yearly income in USD (DO NOT INCLUDE '$' or ',' IN THE NUMBER): 500
Enter yearly expenses in USD (DO NOT INCLUDE '$' or ',' IN THE NUMBER): 200

Year: 1
Yearly income: $500.00
Yearly expenses: $200.00
Net cash flow: $300.00
Ending balance: $1,300.00

Year: 2
Yearly income: $500.00
Yearly expenses: $200.00
Net cash flow: $300.00
Ending balance: $1,600.00

Total income: $1,000.00
Total expenses: $400.00
Total net cash flow: $600.00
Final balance: $1,600.00
```

## How It Works

For each year, the program calculates:

- **Net cash flow** = yearly income − yearly expenses
- **Ending balance** = previous balance + net cash flow

The first year's previous balance is your starting cash. After the last year, it adds up the totals:

- **Total net cash flow** = total income − total expenses
- **Final balance** = starting cash + total net cash flow

## Input Validation

Each input is collected by a helper function that keeps asking until it gets a valid value. It catches two kinds of problems separately: text that isn't a number (such as `abc`, `$500` or `5,000`), and numbers that are zero or negative. Only the input that was wrong gets asked again.

## Future Improvements

- Yearly growth rates for income and expenses
- A warning for any year where the balance goes negative
- Net present value (NPV) using a discount rate
- Allow zero for starting cash and expenses
- Export results to a CSV file

## Author

Your Name

## License

Add a license of your choice (for example, MIT) or remove this section.
