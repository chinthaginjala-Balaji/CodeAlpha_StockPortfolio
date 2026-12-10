
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 400,
    "AMZN": 200
}

portfolio = {}


def display_stocks():
    print("\nAVAILABLE STOCKS")

    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")


def add_stock():
    stock = input("\nEnter stock symbol: ").strip().upper()

    if stock not in stock_prices:
        print("Stock not available!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a quantity greater than zero!")
            return

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid number!")


def view_portfolio():
    if not portfolio:
        print("\nPortfolio is empty!")
        return

    total = 0

    print("\nYOUR PORTFOLIO")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        total += value

        print(f"{stock} | Quantity: {quantity} | Value: ${value}")

    print("-----------------------------")
    print(f"Total Portfolio Value: ${total}")


def save_portfolio():
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")

        total = 0

        for stock, quantity in portfolio.items():
            value = stock_prices[stock] * quantity
            total += value

            file.write(
                f"{stock} | Quantity: {quantity} | Value: ${value}\n"
            )

        file.write(f"\nTotal Portfolio Value: ${total}\n")

    print("\nPortfolio saved successfully!")


def main():
    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. View Available Stocks")
        print("2. Add Stock")
        print("3. View Portfolio")
        print("4. Save Portfolio")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            display_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()

        elif choice == "4":
            save_portfolio()

        elif choice == "5":
            print("Thank you for using Stock Portfolio Tracker!")
            break

        else:
            print("Invalid choice! Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
