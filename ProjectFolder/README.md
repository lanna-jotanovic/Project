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
5. Generate charts (PNG)
6. Transaction & material report
7. Save and exit

## Files
- `Main.py` - runs the menu, manages inventory and transactions, handles CSV loading/saving, and runs reports and charts
- `materials.csv` - stores material names, cost per foot, stock in feet, and minimum margin
- `transactions.csv` - stores recorded material usage transactions
- `material_spend.png` - bar chart of total cost by material
- `usage_by_date.png` - line chart of feet used by date

## Charts
![Total Material Spend by Type](material_spend.png)
This chart shows which materials account for the largest share of job costs so pricing and purchasing stay on track.

![Material Usage (Feet) Over Time](usage_by_date.png)
This chart tracks daily material footage used so shop planning can anticipate restocking needs.

## Simulation
**Question:** How much buffer stock should we keep on hand so we rarely run out of material during a two-week stretch?

**How it works:** Each day over a 14-day period, random demand (25 to 95 ft) is drawn and compared against starting buffer stock levels of 100, 250, 400, and 600 ft across 1,000 simulated periods, counting average days out of stock.

![Simulation results](simulation_results.png)

**Recommendation:** Choose the smallest buffer level that keeps average stockout days below 0.5 days per 14-day period, while weighing holding/storage space and tying up cash in extra steel against the cost of job delays.

**Assumption:** Daily material demand is drawn uniformly at random each day, whereas real welding shops can see sudden spikes from large custom jobs or seasonal fencing demand.

## Author
Lanna Jotanovic