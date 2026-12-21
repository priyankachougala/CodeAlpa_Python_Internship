
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

# Stock prices dictionary
stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1800,
    "WIPRO": 550,
    "RELIANCE": 2900,
    "HCL": 1600
}

portfolio = {}
total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

while True:
    stock_name = input("\nEnter Stock Name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Please try again.")
        print("Available stocks:", ", ".join(stock_prices.keys()))
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid number!")

print("\n====================================")
print("          PORTFOLIO SUMMARY")
print("====================================")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock} | Quantity: {quantity} | Price: Rs.{price} | Total: Rs.{investment}")

print("------------------------------------")
print(f"Total Investment: Rs.{total_investment}")
print("====================================")

# Save portfolio to text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = Rs.{investment}\n")

    file.write(f"\nTotal Investment: Rs.{total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")
