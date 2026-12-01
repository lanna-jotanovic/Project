import csv
import os

MATERIALS_FILE = "materials.csv"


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


materials = load_materials()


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


# Adds a new material or updates an existing one with input validation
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


# Prints the 7-option main menu
def show_menu():
    print("\n--- Ironclad Custom Welding Estimator ---")
    print("1. View material catalog")
    print("2. Add or update material costs")
    print("3. Record a material usage / job transaction (Coming soon)")
    print("4. Show quote history & margin alerts (Coming soon)")
    print("5. Run steel price simulation (Coming soon)")
    print("6. Sales & profitability report (Coming soon)")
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
            print("Coming soon")
        elif choice == "4":
            print("Coming soon")
        elif choice == "5":
            print("Coming soon")
        elif choice == "6":
            print("Coming soon")
        elif choice == "7":
            save_materials(materials)
            print("Saved materials to CSV. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()