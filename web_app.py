"""Serve a browser interface for the stock portfolio tracker."""

import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import stock_tracker


HOST = "127.0.0.1"
PORT = 8001
PROJECT_FOLDER = Path(__file__).parent
WEB_FILES = {
    "/": "index.html",
    "/portfolio.js": "portfolio.js",
    "/styles.css": "styles.css",
}

# This local demo keeps one portfolio shared by browsers using this server.
portfolio = {}


def get_portfolio_data(message):
    """Build the stock list, holdings, and total sent to the browser."""
    holdings = []
    for symbol, quantity in portfolio.items():
        unit_price = stock_tracker.STOCKS[symbol]
        holdings.append(
            {
                "symbol": symbol,
                "name": stock_tracker.STOCK_NAMES[symbol],
                "quantity": quantity,
                "unit_price": unit_price,
                "total_value": stock_tracker.calculate_stock_value(symbol, quantity),
            }
        )

    stocks = [
        {
            "symbol": symbol,
            "name": stock_tracker.STOCK_NAMES[symbol],
            "unit_price": price,
        }
        for symbol, price in stock_tracker.STOCKS.items()
    ]

    return {
        "stocks": stocks,
        "holdings": holdings,
        "overall_total": stock_tracker.calculate_portfolio_total(portfolio),
        "message": message,
    }


class PortfolioRequestHandler(BaseHTTPRequestHandler):
    """Serve the web page and process portfolio API requests."""

    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length > 2048:
            raise ValueError("Request body is too large.")
        raw_body = self.rfile.read(length)
        return json.loads(raw_body.decode("utf-8"))

    def do_GET(self):
        """Serve the page's known static files or current portfolio data."""
        if self.path == "/api/portfolio":
            self.send_json(get_portfolio_data("Add stocks to build your portfolio."))
            return

        file_name = WEB_FILES.get(self.path)
        if file_name is None:
            self.send_error(404, "Page not found.")
            return

        file_path = PROJECT_FOLDER / file_name
        body = file_path.read_bytes()
        content_type = mimetypes.guess_type(file_name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        """Add a stock, clear the portfolio, or save it to CSV."""
        if self.path not in ("/api/add", "/api/clear", "/api/save"):
            self.send_json({"error": "API endpoint not found."}, status=404)
            return

        try:
            data = self.read_json()
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.send_json({"error": "Please send valid JSON data."}, status=400)
            return

        if not isinstance(data, dict):
            self.send_json({"error": "Request data must be a JSON object."}, status=400)
            return

        if self.path == "/api/clear":
            portfolio.clear()
            self.send_json(get_portfolio_data("Portfolio cleared."))
            return

        if self.path == "/api/save":
            if not portfolio:
                self.send_json(
                    {"error": "Add at least one stock before saving."}, status=400
                )
                return
            if not stock_tracker.save_portfolio(portfolio):
                self.send_json(
                    {"error": "The CSV could not be saved. Check the server terminal."},
                    status=500,
                )
                return
            self.send_json(
                get_portfolio_data(
                    f"Portfolio saved successfully as {stock_tracker.CSV_FILE.name}."
                )
            )
            return

        symbol = data.get("symbol")
        if not isinstance(symbol, str):
            self.send_json({"error": "Choose a stock symbol from the list."}, status=400)
            return
        symbol = symbol.strip().upper()
        if symbol not in stock_tracker.STOCKS:
            self.send_json({"error": "Choose a stock symbol from the list."}, status=400)
            return

        quantity_text = data.get("quantity")
        if not isinstance(quantity_text, str):
            self.send_json({"error": "Enter a whole-number quantity."}, status=400)
            return
        try:
            quantity = int(quantity_text.strip())
        except ValueError:
            self.send_json({"error": "Enter a whole-number quantity."}, status=400)
            return
        if quantity <= 0:
            self.send_json({"error": "Quantity must be greater than zero."}, status=400)
            return

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        self.send_json(
            get_portfolio_data(f"Added {quantity} share(s) of {symbol}.")
        )


def main():
    """Start the local browser app."""
    server = ThreadingHTTPServer((HOST, PORT), PortfolioRequestHandler)
    print(f"Stock Portfolio Tracker is ready at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping the stock portfolio server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
