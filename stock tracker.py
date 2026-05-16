import csv
from datetime import datetime

# -------------------------------
# STOCK PRICE DATABASE
# -------------------------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3500,
    "MSFT": 330
}

portfolio = {}
total_investment = 0

# -------------------------------
# WELCOME SCREEN
# -------------------------------
print("=" * 50)
print("📈 WELCOME TO STOCK PORTFOLIO TRACKER")
print("=" * 50)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} -> ${price}")

# -------------------------------
# USER INPUT
# -------------------------------
while True:
    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Invalid stock symbol! Please try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity for {stock_name}: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    except ValueError:
        print("❌ Please enter a valid number.")

# -------------------------------
# PORTFOLIO SUMMARY
# -------------------------------
print("\n" + "=" * 50)
print("📊 PORTFOLIO SUMMARY")
print("=" * 50)

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock}")
    print(f"  Quantity : {quantity}")
    print(f"  Price    : ${price}")
    print(f"  Value    : ${investment}")
    print("-" * 40)

print(f"\n💰 Total Investment Value = ${total_investment}")

# -------------------------------
# SAVE TO CSV FILE
# -------------------------------
save_option = input("\nDo you want to save the report? (yes/no): ").lower()

if save_option == "yes":

    filename = "portfolio_report.csv"

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        # Header
        writer.writerow(["Stock", "Quantity", "Price", "Investment"])

        # Data Rows
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            writer.writerow([stock, quantity, price, investment])

        # Total
        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total_investment])

        # Timestamp
        writer.writerow(["Generated On", datetime.now()])

    print(f"✅ Portfolio saved successfully as '{filename}'")

else:
    print("📁 Report not saved.")

print("\n🚀 Thank you for using Stock Portfolio Tracker!")