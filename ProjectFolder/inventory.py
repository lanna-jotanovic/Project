import csv
import os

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


# Displays all materials and their current details
def view_materials(materials):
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
def add_or_update_material(materials):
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

# Checks whether a string can be safely converted to a positive integer
def is_positive_int(text):
    try:
        value = int(text)
        return str(value) == text.strip() and value > 0
    except ValueError:
        return False


# Checks whether a string matches a valid YYYY-MM-DD date format
def is_valid_date(text):
    if len(text) != 10:
        return False
    if text[4] != "-" or text[7] != "-":
        return False

    year_part = text[0:4]
    month_part = text[5:7]
    day_part = text[8:10]

    if not (year_part.isdigit() and month_part.isdigit() and day_part.isdigit()):
        return False

    month = int(month_part)
    day = int(day_part)
    if month < 1 or month > 12:
        return False
    if day < 1 or day > 31:
        return False

    return True

# Records a material usage transaction, validates input, and updates stock
def record_transaction(materials, transactions):
    print("\n--- Record Material Usage Transaction ---")
    if not materials:
        print("No materials in catalog yet. Add a material in option 2 first.")
        return

    tx_date = ""
    while not is_valid_date(tx_date):
        tx_date = input("Job date (YYYY-MM-DD, e.g., 2026-11-18): ").strip()
        if not is_valid_date(tx_date):
            print("Invalid date format. Please enter a date like 2026-11-18.")

    item_name = input("Material name (must already exist in catalog): ").strip().lower()
    while item_name not in materials:
        print("Material not found in catalog. Add new materials in option 2 first.")
        item_name = input("Material name (must already exist in catalog): ").strip().lower()

    available_stock = materials[item_name]["stock_ft"]
    print(f"Available stock for '{item_name}': {available_stock} ft")

    if available_stock <= 0:
        print(f"Cannot record usage: '{item_name}' has 0 ft in stock.")
        return

    feet_used = 0
    while feet_used == 0:
        feet_input = input("Feet used (whole number): ").strip()
        if not is_positive_int(feet_input):
            print("Please enter a positive whole number greater than 0.")
        else:
            candidate_feet = int(feet_input)
            if candidate_feet > available_stock:
                print(f"Not enough stock. Only {available_stock} ft available for '{item_name}'.")
            else:
                feet_used = candidate_feet

    materials[item_name]["stock_ft"] -= feet_used
    total_cost = round(feet_used * materials[item_name]["cost_per_ft"], 2)

    transactions.append({
        "date": tx_date,
        "material": item_name,
        "feet_used": feet_used,
        "total_cost": total_cost,
    })
    print(
        f"Recorded job usage: {feet_used} ft of '{item_name}' on {tx_date} "
        f"(${total_cost:.2f}). Remaining stock: {materials[item_name]['stock_ft']} ft."
    )