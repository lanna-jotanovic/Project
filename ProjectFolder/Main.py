import csv
import os
import matplotlib.pyplot as plt

MATERIALS_FILE = "materials.csv"
TRANSACTIONS_FILE = "transactions.csv"


# Loads material data from materials.csv into a dictionary
def load_materials():
    data = {}
    if os.path.exists(MATERIALS_FILE):
        with open(MATERIALS_FILE, mode="r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 4:
                    name = row[0]
                    cost_per_ft = float(row[1])
                    stock_ft = int(row[2])
                    min_margin = float(row[3])
                    data[name] = {
                        "cost_per_ft": cost_per_ft,
                        "stock_ft": stock_ft,
                        "min_margin": min_margin,
                    }
    return data


# Saves the materials dictionary back to materials.csv
def save_materials(data):
    with open(MATERIALS_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        for name, details in data.items():
            writer.writerow([
                name,
                details["cost_per_ft"],
                details["stock_ft"],
                details["min_margin"],
            ])


# Loads past transactions from transactions.csv into a list of dictionaries
def load_transactions():
    records = []
    if os.path.exists(TRANSACTIONS_FILE):
        with open(TRANSACTIONS_FILE, mode="r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 4:
                    records.append({
                        "date": row[0],
                        "material": row[1],
                        "feet_used": int(row[2]),
                        "total_cost": float(row[3]),
                    })
    return records


# Saves the transactions list back to transactions.csv
def save_transactions(records):
    with open(TRANSACTIONS_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        for tx in records:
            writer.writerow([
                tx["date"],
                tx["material"],
                tx["feet_used"],
                tx["total_cost"],
            ])


materials = load_materials()
transactions = load_transactions()


# Displays all materials and their current details
def view_materials():
    print("\n--- Material Catalog ---")
    if not materials:
        print("No materials in catalog.")
        return
    for item, details in materials.items():
        print(f"Item: {item}")
        print(f"  - Cost per ft: ${details['cost_per_ft']:.2f}")
        print(f"  - Stock (ft): {details['stock_ft']}")
        print(f"  - Min Margin: {details['min_margin'] * 100:.0f}%")
        print("-" * 30)


# Adds a new material or updates an existing one with basic input validation
def add_or_update_material():
    print("\n--- Add or Update Material ---")
    item_name = input("Enter material name (e.g., 3_inch_pipe): ").strip().lower()

    cost_input = input("Enter cost per foot ($): ").strip()
    while not cost_input.replace(".", "", 1).isdigit():
        print("Invalid input. Please enter a number (like 3.50).")
        cost_input = input("Enter cost per foot ($): ").strip()
    cost = float(cost_input)

    stock_input = input("Enter stock quantity in feet (whole number): ").strip()
    while not stock_input.isdigit():
        print("Invalid input. Please enter a whole number.")
        stock_input = input("Enter stock quantity in feet (whole number): ").strip()
    stock = int(stock_input)

    if item_name in materials:
        materials[item_name]["cost_per_ft"] = cost
        materials[item_name]["stock_ft"] += stock
        print(f"Updated '{item_name}' (new cost: ${cost:.2f}, added {stock} ft).")
    else:
        materials[item_name] = {
            "cost_per_ft": cost,
            "stock_ft": stock,
            "min_margin": 0.35,
        }
        print(f"Added '{item_name}' to catalog.")


# Records a material usage transaction, validates input, and lowers stock
def record_transaction():
    print("\n--- Record Material Usage Transaction ---")
    if not materials:
        print("No materials available to record a transaction.")
        return

    tx_date = input("Enter date (YYYY-MM-DD): ").strip()
    while len(tx_date) == 0:
        print("Date cannot be empty.")
        tx_date = input("Enter date (YYYY-MM-DD): ").strip()

    item_name = input("Enter material name: ").strip().lower()
    while item_name not in materials:
        print("That material does not exist in the catalog. Try again.")
        item_name = input("Enter material name: ").strip().lower()

    available_stock = materials[item_name]["stock_ft"]
    print(f"Available stock for '{item_name}': {available_stock} ft")

    feet_input = input("Enter feet used (whole number): ").strip()
    while True:
        if not feet_input.isdigit():
            print("Invalid input. Please enter a positive whole number.")
        else:
            feet_used = int(feet_input)
            if feet_used <= 0:
                print("Feet used must be greater than 0.")
            elif feet_used > available_stock:
                print(f"Not enough stock! Only {available_stock} ft available.")
            else:
                break
        feet_input = input("Enter feet used (whole number): ").strip()

    materials[item_name]["stock_ft"] -= feet_used
    total_cost = round(feet_used * materials[item_name]["cost_per_ft"], 2)

    new_tx = {
        "date": tx_date,
        "material": item_name,
        "feet_used": feet_used,
        "total_cost": total_cost,
    }
    transactions.append(new_tx)
    print(
        f"Recorded transaction: {feet_used} ft of '{item_name}' on {tx_date} "
        f"(Cost: ${total_cost:.2f}). Remaining stock: {materials[item_name]['stock_ft']} ft."
    )


# Prints a text summary report of transactions and group totals by material
def generate_text_report():
    print("\n--- Ironclad Custom Welding Transaction Report ---")
    if not transactions:
        print("No transactions recorded yet. Record a transaction first to see a report.")
        return

    tx_count = len(transactions)
    total_feet = sum(tx["feet_used"] for tx in transactions)
    total_revenue_or_cost = sum(tx["total_cost"] for tx in transactions)
    avg_tx_value = total_revenue_or_cost / tx_count

    totals_by_material = {}
    feet_by_material = {}
    for tx in transactions:
        mat = tx["material"]
        totals_by_material[mat] = totals_by_material.get(mat, 0.0) + tx["total_cost"]
        feet_by_material[mat] = feet_by_material.get(mat, 0) + tx["feet_used"]

    top_material = max(totals_by_material, key=totals_by_material.get)
    top_amount = totals_by_material[top_material]

    print(f"Transactions recorded: {tx_count}")
    print(f"Total feet used:       {total_feet} ft")
    print(f"Total material value:  ${total_revenue_or_cost:.2f}")
    print(f"Average per job:       ${avg_tx_value:.2f}")
    print(f"Top material:          {top_material} (${top_amount:.2f})")

    print("\nTotals by material:")
    for mat, amount in totals_by_material.items():
        print(f"  {mat:<16} ${amount:.2f} ({feet_by_material[mat]} ft)")

# Generates two PNG charts using matplotlib and saves them in the project folder
def generate_charts():
    print("\n--- Generate Business Charts ---")
    if not transactions:
        print("No transactions available yet. Record a transaction first to generate charts.")
        return

    spend_by_material = {}
    feet_by_date = {}

    for tx in transactions:
        mat = tx["material"]
        dt = tx["date"]
        spend_by_material[mat] = spend_by_material.get(mat, 0.0) + tx["total_cost"]
        feet_by_date[dt] = feet_by_date.get(dt, 0) + tx["feet_used"]

    # Chart 1: Bar chart of total spend by material
    materials_list = list(spend_by_material.keys())
    spend_values = list(spend_by_material.values())

    plt.figure(figsize=(8, 5))
    plt.bar(materials_list, spend_values)
    plt.title("Total Material Spend by Type")
    plt.xlabel("Material")
    plt.ylabel("Total Cost ($)")
    plt.tight_layout()
    plt.savefig("material_spend.png")
    plt.close()

    # Chart 2: Line chart of material usage (feet) by date
    sorted_dates = sorted(feet_by_date.keys())
    feet_values = [feet_by_date[d] for d in sorted_dates]

    plt.figure(figsize=(8, 5))
    plt.plot(sorted_dates, feet_values, marker="o")
    plt.title("Material Usage (Feet) Over Time")
    plt.xlabel("Date")
    plt.ylabel("Feet Used")
    plt.tight_layout()
    plt.savefig("usage_by_date.png")
    plt.close()

    print("Saved charts: 'material_spend.png' and 'usage_by_date.png'")


# Prints the 7-option main menu
def show_menu():
    print("\n--- Ironclad Custom Welding Estimator ---")
    print("1. View material catalog")
    print("2. Add or update material costs")
    print("3. Record a material usage / job transaction")
    print("4. Show quote history & margin alerts (Coming soon)")
    print("5. Generate charts (PNG)")
    print("6. Transaction & material report")
    print("7. Save and exit")


# Runs the main program loop
def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            view_materials()
        elif choice == "2":
            add_or_update_material()
        elif choice == "3":
            record_transaction()
        elif choice == "4":
            print("Coming soon")
        elif choice == "5":
            generate_charts()
        elif choice == "6":
            generate_text_report()
        elif choice == "7":
            save_materials(materials)
            save_transactions(transactions)
            print("Saved materials and transactions to CSV. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()