"""A simple command-line stock portfolio tracker."""

import csv
from pathlib import Path


# These are sample hardcoded prices for this project, not live market prices.
STOCKS = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 190.00,
}

STOCK_NAMES = {
    "AAPL": "Apple Inc.",
    "TSLA": "Tesla, Inc.",
    "GOOGL": "Alphabet Inc.",
    "MSFT": "Microsoft Corporation",
    "AMZN": "Amazon.com, Inc.",
}

CSV_FILE = Path(__file__).with_name("portfolio.csv")


def display_available_stocks():
    """Show the stock symbols and sample prices that can be selected."""
    print("\nAvailable stocks (sample prices, not live market prices):")
    for symbol, price in STOCKS.items():
        print(f"  {symbol:<6} {STOCK_NAMES[symbol]:<24} ${price:,.2f} per share")


def get_positive_quantity(symbol):
    """Keep asking until the user enters a whole-number quantity above zero."""
    while True:
        quantity_text = input(f"Enter the quantity of {symbol} shares: ").strip()
        try:
            quantity = int(quantity_text)
        except ValueError:
            print("Please enter a whole number, such as 1 or 5.")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        return quantity


def collect_portfolio():
    """Collect valid stock selections and combine duplicate symbols."""
    portfolio = {}
    print("\nEnter a stock symbol to add it, or type DONE to finish.")

    while True:
        symbol = input("Stock symbol: ").strip().upper()

        if symbol == "DONE":
            break
        if symbol not in STOCKS:
            print("That symbol is not in the available stock list. Try again.")
            continue

        quantity = get_positive_quantity(symbol)
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_stock_value(symbol, quantity):
    """Return the value of one stock holding."""
    return STOCKS[symbol] * quantity


def calculate_portfolio_total(portfolio):
    """Return the combined value of all stock holdings."""
    return sum(
        calculate_stock_value(symbol, quantity)
        for symbol, quantity in portfolio.items()
    )


def display_portfolio(portfolio):
    """Print each holding and the total investment value."""
    print("\nYour Stock Portfolio")
    print("-" * 82)
    print(
        f"{'Symbol':<8}{'Stock name':<27}{'Quantity':>10}"
        f"{'Unit price':>17}{'Value':>20}"
    )
    print("-" * 82)

    for symbol, quantity in portfolio.items():
        unit_price = STOCKS[symbol]
        total_value = calculate_stock_value(symbol, quantity)
        unit_price_text = f"${unit_price:,.2f}"
        total_value_text = f"${total_value:,.2f}"
        print(
            f"{symbol:<8}{STOCK_NAMES[symbol]:<27}{quantity:>10}"
            f"{unit_price_text:>17}{total_value_text:>20}"
        )

    print("-" * 82)
    total = calculate_portfolio_total(portfolio)
    print(f"{'Overall portfolio investment:':>62} ${total:,.2f}")


def save_portfolio(portfolio):
    """Save stock holdings and the overall total to a CSV file."""
    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8") as csv_file:
            fieldnames = [
                "Symbol",
                "Stock Name",
                "Quantity",
                "Unit Price",
                "Total Value",
            ]
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()

            for symbol, quantity in portfolio.items():
                writer.writerow(
                    {
                        "Symbol": symbol,
                        "Stock Name": STOCK_NAMES[symbol],
                        "Quantity": quantity,
                        "Unit Price": f"{STOCKS[symbol]:.2f}",
                        "Total Value": f"{calculate_stock_value(symbol, quantity):.2f}",
                    }
                )

            writer.writerow(
                {
                    "Symbol": "PORTFOLIO TOTAL",
                    "Total Value": f"{calculate_portfolio_total(portfolio):.2f}",
                }
            )
    except OSError as error:
        print(f"Could not save the CSV file: {error}")
        return False

    print(f"Portfolio saved successfully to: {CSV_FILE}")
    return True


def ask_to_save():
    """Ask the user whether the portfolio should be saved."""
    while True:
        answer = input("\nSave this portfolio to a CSV file? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer with 'y' or 'n'.")


def main():
    """Run the stock portfolio tracker."""
    print("Welcome to the Stock Portfolio Tracker!")
    print("Stock prices are sample hardcoded values, not live market prices.")
    display_available_stocks()

    portfolio = collect_portfolio()
    if not portfolio:
        print("\nNo stocks were added. There is no portfolio to display or save.")
        return

    display_portfolio(portfolio)
    if ask_to_save():
        save_portfolio(portfolio)
    else:
        print("Portfolio was not saved.")


if __name__ == "__main__":
    main()
