
import json
import os

FILE_NAME = "portfolio.json"


# Load Data
def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Error loading data!")

    return []


# Save Data
def save_data(portfolio):
    with open(FILE_NAME, "w") as file:
        json.dump(portfolio, file, indent=4)


# Add Stock
def add_stock(portfolio):
    print("\n===== ADD STOCK =====")

    stock_name = input("Enter Stock Name: ").strip()

    if not stock_name:
        print("Stock Name cannot be empty!")
        return

    try:
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Purchase Price: "))

        if quantity <= 0 or price <= 0:
            print("Quantity and Price must be greater than 0!")
            return

        total = quantity * price

        stock = {
            "name": stock_name,
            "quantity": quantity,
            "price": price,
            "total": total
        }

        portfolio.append(stock)
        save_data(portfolio)

        print("Stock Added Successfully!")

    except ValueError:
        print("Please Enter Valid Numbers!")


# View Portfolio
def view_portfolio(portfolio):
    print("\n===== YOUR PORTFOLIO =====")

    if not portfolio:
        print("Portfolio is Empty!")
        return

    total_investment = 0

    for stock in portfolio:
        print("\nStock Name:", stock["name"])
        print("Quantity:", stock["quantity"])
        print("Purchase Price:", stock["price"])
        print("Total Investment:", stock["total"])

        total_investment += stock["total"]

    print("\nTotal Investment:", total_investment)


# Delete Stock
def delete_stock(portfolio):
    if not portfolio:
        print("No Stocks Available!")
        return

    stock_name = input("Enter Stock Name to Delete: ").strip()

    for stock in portfolio:
        if stock["name"].lower() == stock_name.lower():
            portfolio.remove(stock)
            save_data(portfolio)
            print("Stock Deleted Successfully!")
            return

    print("Stock Not Found!")


# Search Stock
def search_stock(portfolio):
    print("\n===== SEARCH STOCK =====")

    stock_name = input("Enter Stock Name to Search: ").strip()

    found = False

    for stock in portfolio:
        if stock["name"].lower() == stock_name.lower():

            print("\nStock Found!")
            print("Stock Name:", stock["name"])
            print("Quantity:", stock["quantity"])
            print("Purchase Price:", stock["price"])
            print("Total Investment:", stock["total"])

            found = True

    if not found:
        print("Stock Not Found!")


# Main Program
portfolio = load_data()

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Delete Stock")
    print("4. Search Stock")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_stock(portfolio)

    elif choice == "2":
        view_portfolio(portfolio)

    elif choice == "3":
        delete_stock(portfolio)

    elif choice == "4":
        search_stock(portfolio)

    elif choice == "5":
        print("Thank You for Using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid Choice! Please Select 1 to 5.")
