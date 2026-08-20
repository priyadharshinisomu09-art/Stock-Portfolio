# Stock prices
stocks = {
    "apple": 180,
    "tesla": 250,
    "google": 300,
    "amazon": 200,
    "microsoft": 150
}

# User input
stock = input("Enter stock name: ").lower()
quantity = int(input("Enter quantity: "))

# Check if stock exists
if stock in stocks:
    total = stocks[stock] * quantity
    print("Total Investment = ₹", total)
else:
    print("Stock not found!")