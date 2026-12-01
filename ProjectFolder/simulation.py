import random
import matplotlib.pyplot as plt

# Simulation settings (commented variables at top of module)
PERIOD_DAYS = 14          # number of days simulated per trial
MIN_DAILY_FEET = 25       # minimum material demand (feet) on a given day
MAX_DAILY_FEET = 95       # maximum material demand (feet) on a given day
TRIALS = 1000             # number of simulation trials to run per buffer option
MAX_STOCKOUT_DAYS = 0.5   # target average stockout days per period to be "good enough"


# Simulates one period (14 days) for a given starting buffer stock and returns stockout days
def simulate_period(buffer_stock_ft):
    remaining_stock = buffer_stock_ft
    stockout_days = 0

    for day in range(PERIOD_DAYS):
        daily_demand = random.randint(MIN_DAILY_FEET, MAX_DAILY_FEET)
        if daily_demand > remaining_stock:
            stockout_days += 1
            remaining_stock = 0
        else:
            remaining_stock -= daily_demand

    return stockout_days


# Runs many trials for one buffer option and returns the average stockout days
def average_stockout_days(buffer_stock_ft, trials):
    total_stockout_days = 0
    for trial in range(trials):
        total_stockout_days += simulate_period(buffer_stock_ft)
    return total_stockout_days / trials


# Compares buffer options, prints a table, makes a recommendation, and saves a chart
def run_simulation():
    print("\n--- Ironclad Custom Welding Stock Buffer Simulation ---")
    buffer_options = [100, 250, 400, 600]
    avg_results = []

    print(f"Simulating {TRIALS} periods ({PERIOD_DAYS} days each) per buffer level...")
    print("Buffer (ft)   Avg Stockout Days")
    for buffer_ft in buffer_options:
        avg_days = average_stockout_days(buffer_ft, TRIALS)
        avg_results.append(avg_days)
        print(f"{buffer_ft:<13} {round(avg_days, 2)}")

    recommended_buffer = 0
    for i in range(len(buffer_options)):
        if avg_results[i] < MAX_STOCKOUT_DAYS and recommended_buffer == 0:
            recommended_buffer = buffer_options[i]

    if recommended_buffer == 0:
        print("\nRecommendation: None of the tested buffers met the target. Test a higher buffer.")
    else:
        print(
            f"\nRecommendation: Keep at least {recommended_buffer} ft of buffer stock "
            f"(average stockouts under {MAX_STOCKOUT_DAYS} days per {PERIOD_DAYS}-day period)."
        )

    plt.figure(figsize=(8, 5))
    plt.bar([str(b) for b in buffer_options], avg_results)
    plt.title("Average Stockout Days by Buffer Stock Level")
    plt.xlabel("Buffer Stock (ft)")
    plt.ylabel("Avg Stockout Days (14-Day Period)")
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    plt.close()
    print("Saved simulation chart: 'simulation_results.png'")