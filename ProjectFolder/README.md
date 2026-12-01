# Ironclad Custom Welding Estimator

## Business Problem
Custom welding and fabrication shops need a clear way to track steel and material stock, costs per foot, and recorded material usage across jobs so records stay consistent between sessions instead of getting lost when the program closes.

## Business Question
How much material stock and cost is used across jobs, and which materials need to be restocked or repriced?

## How to Run
1. Open the project folder in VS Code.
2. Run `Main.py`.
3. Choose an option from the menu (`1-7`).

## Menu Options
1. View material catalog
2. Add or update material costs
3. Record a material usage / job transaction
4. Show quote history & margin alerts (Coming soon)
5. Run steel price simulation (Coming soon)
6. Sales & profitability report (Coming soon)
7. Save and exit

## Files
- `Main.py` - runs the menu, manages inventory and transactions, and handles CSV loading/saving
- `materials.csv` - stores material names, cost per foot, stock in feet, and minimum margin
- `transactions.csv` - stores recorded material usage transactions

## Author
Lanna Jotanovic