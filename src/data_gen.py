import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

# Create folders if not exist
os.makedirs("../data/raw", exist_ok=True)

# Generate synthetic dataset
n = 1000  # number of rows
data = {
    "city": np.random.choice(["Mumbai", "Delhi", "Bangalore", "Chennai", "Hyderabad"], size=n),
    "year": np.random.randint(2015, 2025, size=n),
    "month": np.random.randint(1, 13, size=n),
    "population": np.random.randint(5_00_000, 2_00_00_000, size=n),
    "energy_consumption": np.random.uniform(1000, 50000, size=n).round(2),  # kWh
    "renewable_share": np.random.uniform(5, 60, size=n).round(2)  # %
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
output_path = "../data/raw/city_energy.csv"
df.to_csv(output_path, index=False)

print(f"✅ Dataset generated and saved at {output_path}")

