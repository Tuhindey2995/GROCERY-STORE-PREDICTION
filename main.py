import pandas as pd

# Load dataset
data = pd.read_csv("grocery_data.csv")

# Function to check profit or loss
def check_profit(cp, sp):
    if sp > cp:
        return 1   # Profit
    else:
        return 0   # Loss or no profit

# Apply function to dataset
data['profit_status'] = data.apply(lambda row: check_profit(row['cost_price'], row['selling_price']), axis=1)

# Display result
print(data)

# Optional: overall store result
if data['profit_status'].mean() > 0.5:
    print("\nOverall Store Status: PROFIT")
else:
    print("\nOverall Store Status: LOSS")