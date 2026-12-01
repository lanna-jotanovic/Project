import matplotlib.pyplot as plt


# Prints a text summary report of transactions and group totals by material
def generate_text_report(transactions):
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
def generate_charts(transactions):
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