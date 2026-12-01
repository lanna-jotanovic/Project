import inventory
import reports
import simulation


# Prints the 7-option main menu
def show_menu():
    print("\n--- Ironclad Custom Welding Estimator ---")
    print("1. View material catalog")
    print("2. Add or update material costs")
    print("3. Record a material usage / job transaction")
    print("4. Run stock buffer simulation")
    print("5. Generate charts (PNG)")
    print("6. Transaction & material report")
    print("7. Save and exit")


# Runs the main program loop
def main():
    materials = inventory.load_materials()
    transactions = inventory.load_transactions()

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            inventory.view_materials(materials)
        elif choice == "2":
            inventory.add_or_update_material(materials)
        elif choice == "3":
            inventory.record_transaction(materials, transactions)
        elif choice == "4":
            simulation.run_simulation()
        elif choice == "5":
            reports.generate_charts(transactions)
        elif choice == "6":
            reports.generate_text_report(transactions)
        elif choice == "7":
            inventory.save_materials(materials)
            inventory.save_transactions(transactions)
            print("Saved materials and transactions to CSV. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()