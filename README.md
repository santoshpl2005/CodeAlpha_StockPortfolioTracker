# CodeAlpha Stock Portfolio Tracker

## Project description

A beginner-friendly command-line program for creating a small stock portfolio.
It accepts stock symbols and share quantities, calculates each holding's value
and the overall investment, and can save the results to a CSV file. A local
browser interface is also included.

**Important:** Stock prices are sample hardcoded values for this project. They
are not live market prices and should not be used for investment decisions.

## Features

- Lists five available stock symbols with sample prices.
- Accepts multiple stocks and combines quantities for repeated symbols.
- Rejects unknown symbols and invalid, zero, or negative quantities.
- Displays stock name, quantity, unit price, holding value, and portfolio total.
- Optionally saves the portfolio to `portfolio.csv`.
- Shows a success message after the CSV file is written.
- Includes a browser interface served by Python's standard library.

## Technologies used

- Python 3.10 or later
- Python standard library: `csv`, `pathlib`, `http.server`, and `json`
- HTML, CSS, and JavaScript for the browser interface

No external packages are required, so a `requirements.txt` file is not needed.

## Python installation requirements

Install Python 3.10 or later from [python.org](https://www.python.org/downloads/)
and make sure it is available in your terminal. In VS Code, install the Python
extension and select your Python interpreter.

## Download or clone

After creating a separate GitHub repository named `CodeAlpha_StockPortfolioTracker`,
clone it with:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/CodeAlpha_StockPortfolioTracker.git
cd CodeAlpha_StockPortfolioTracker
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. Alternatively, use
GitHub's **Code > Download ZIP** option and extract the project folder.

## Run the project

Open the project folder in VS Code, open its terminal, and run:

```powershell
py -3 stock_tracker.py
```

Enter a listed symbol and its share quantity. Continue adding holdings, then
type `DONE`. Choose `y` when asked to save the CSV file. The generated
`portfolio.csv` is stored beside the Python file and is excluded from Git
because it contains user-created portfolio data.

## Run the browser version

Open the project folder in the VS Code terminal and start the local server:

```powershell
py -3 web_app.py
```

Keep the terminal open, then open <http://127.0.0.1:8001> in your browser.
Select a stock, enter a quantity, and choose **Add to portfolio**. Use
**Save CSV** to write `portfolio.csv` beside the Python files. Press **Ctrl+C**
in the terminal to stop the server. This local demo keeps one portfolio shared
by browsers connected to the running server.

## Sample output

```text
Welcome to the Stock Portfolio Tracker!
Stock prices are sample hardcoded values, not live market prices.

Available stocks (sample prices, not live market prices):
  AAPL   Apple Inc.               $180.00 per share

Stock symbol: AAPL
Enter the quantity of AAPL shares: 2
Added 2 share(s) of AAPL.
Stock symbol: DONE

Your Stock Portfolio
Symbol  Stock name                   Quantity       Unit price               Value
AAPL    Apple Inc.                          2         $180.00            $360.00
Overall portfolio investment: $360.00

Save this portfolio to a CSV file? (y/n): y
Portfolio saved successfully to: ...\portfolio.csv
```

## Concepts learned

- Dictionaries for stock prices and names
- Loops and conditional statements
- Functions and return values
- User input validation and string methods
- Arithmetic for holding values and portfolio totals
- CSV file writing with Python's standard library

## Author

Santosh Lamani

## Internship

CodeAlpha Python Programming Internship
