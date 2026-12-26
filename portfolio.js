const stockForm = document.querySelector("#stock-form");
const symbolSelect = document.querySelector("#symbol");
const quantityInput = document.querySelector("#quantity");
const holdingsBody = document.querySelector("#holdings");
const totalElement = document.querySelector("#overall-total");
const statusElement = document.querySelector("#status");
const saveButton = document.querySelector("#save-button");
const clearButton = document.querySelector("#clear-button");

const currency = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
});

function renderPortfolio(data) {
  statusElement.textContent = data.message;
  totalElement.textContent = currency.format(data.overall_total);

  if (symbolSelect.options.length === 0) {
    for (const stock of data.stocks) {
      const option = document.createElement("option");
      option.value = stock.symbol;
      option.textContent =
        `${stock.symbol} — ${stock.name} (${currency.format(stock.unit_price)} per share)`;
      symbolSelect.append(option);
    }
  }

  holdingsBody.replaceChildren();
  if (data.holdings.length === 0) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 5;
    cell.className = "empty-row";
    cell.textContent = "No stocks added yet.";
    row.append(cell);
    holdingsBody.append(row);
  } else {
    for (const holding of data.holdings) {
      const row = document.createElement("tr");
      const values = [
        holding.symbol,
        holding.name,
        holding.quantity,
        currency.format(holding.unit_price),
        currency.format(holding.total_value),
      ];

      for (const value of values) {
        const cell = document.createElement("td");
        cell.textContent = value;
        row.append(cell);
      }

      holdingsBody.append(row);
    }
  }

  const hasHoldings = data.holdings.length > 0;
  saveButton.disabled = !hasHoldings;
  clearButton.disabled = !hasHoldings;
}

async function request(path, data) {
  const options = data === undefined
    ? {}
    : {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      };

  try {
    const response = await fetch(path, options);
    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "The request could not be completed.");
    }
    renderPortfolio(result);
  } catch (error) {
    statusElement.textContent = `Unable to reach the tracker: ${error.message}`;
  }
}

stockForm.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!stockForm.reportValidity()) {
    return;
  }

  request("/api/add", {
    symbol: symbolSelect.value,
    quantity: quantityInput.value,
  });
});

saveButton.addEventListener("click", () => {
  request("/api/save", {});
});

clearButton.addEventListener("click", () => {
  if (window.confirm("Clear all stocks from this portfolio?")) {
    request("/api/clear", {});
  }
});

request("/api/portfolio");
