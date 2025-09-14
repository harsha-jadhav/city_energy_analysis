#!/usr/bin/env python3
"""
Interactive console predictor for city energy consumption.

Usage: 
    Activate your .venv in VS Code terminal, then:
    python scripts\predict_energy.py
"""

import sys
import joblib
import numpy as np
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parents[1] / "models"   # ../models
MODEL_FILENAME = "energy_model_rf.pkl"  # same name you saved earlier


# -------------------------
# Input parsing / validation
# -------------------------
def parse_zone(inp: str, valid_zones=(1,2,3,4,5)):
    """
    Accepts input like "Zone_1", "zone1", "1", or "1 ".
    Returns an integer zone id.
    """
    if inp is None:
        raise ValueError("No input provided for zone.")
    s = inp.strip().lower()
    # allow "zone_1" or "zone1"
    if s.startswith("zone"):
        s = s.replace("zone", "").replace("_", "").strip()
    if not s:
        raise ValueError("Empty zone input.")
    if not s.isdigit():
        raise ValueError("Zone must be a number or 'Zone_x' format.")
    zone = int(s)
    if zone not in valid_zones:
        raise ValueError(f"Zone must be one of {valid_zones}.")
    return zone


def parse_float_in_range(inp: str, name: str, min_val: float, max_val: float):
    try:
        val = float(inp)
    except Exception:
        raise ValueError(f"{name} must be a number.")
    if not (min_val <= val <= max_val):
        raise ValueError(f"{name} must be between {min_val} and {max_val}.")
    return val


def parse_event(inp: str):
    s = inp.strip()
    if s == "":
        raise ValueError("Event input empty.")
    if s not in ("0", "1"):
        raise ValueError("Event must be 0 (No) or 1 (Yes).")
    return int(s)


# -------------------------
# Model loading / training
# -------------------------
def load_model(model_path: Path):
    if not model_path.exists():
        return None
    return joblib.load(model_path)


def train_and_save_quick_model(csv_path: Path, model_path: Path):
    """
    If no saved model exists, this function will train a RandomForest on the CSV and save it.
    This keeps the script self-contained for quick demos.
    """
    import pandas as pd
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.model_selection import train_test_split

    print("Training a new RandomForest model from CSV (this may take few seconds)...")
    df = pd.read_csv(csv_path, parse_dates=["Date"])
    # ensure ZoneID numeric if stored as "Zone_1"
    if df["ZoneID"].dtype == object:
        df["ZoneID"] = df["ZoneID"].str.replace("Zone_", "", regex=False).astype(int)

    X = df[["ZoneID", "AvgTemperature", "Humidity", "SpecialEvent"]]
    y = df["EnergyConsumption"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    joblib.dump(model, model_path)
    print("Model trained and saved to:", model_path)
    return model


# -------------------------
# Main interactive loop
# -------------------------
def main():
    model_path = MODELS_DIR / MODEL_FILENAME
    model = load_model(model_path)
    if model is None:
        print(f"No model found at {model_path}.")
        # attempt to locate CSV and offer to train
        default_csv = Path(__file__).resolve().parents[1] / "data" / "raw" / "city_energy_2023.csv"
        if default_csv.exists():
            ans = input("Train a model now from local CSV? (y/n) [y]: ").strip().lower() or "y"
            if ans == "y":
                model = train_and_save_quick_model(default_csv, model_path)
            else:
                print("Model is required to make predictions. Exiting.")
                sys.exit(1)
        else:
            print("CSV dataset not found. Please train the model in the notebook and save it to ../models/")
            sys.exit(1)

    print("\nCity Energy Consumption Predictor")
    print("Enter values or type 'exit' to quit.\n")

    while True:
        try:
            raw_zone = input("Zone (1-5 or 'Zone_1'): ")
            if raw_zone.strip().lower() == "exit":
                break
            zone = parse_zone(raw_zone)

            raw_temp = input("Tomorrow's Avg Temperature (°C) (e.g. 28.5): ")
            if raw_temp.strip().lower() == "exit":
                break
            temp = parse_float_in_range(raw_temp, "Temperature", -50.0, 60.0)

            raw_hum = input("Tomorrow's Humidity (0-100): ")
            if raw_hum.strip().lower() == "exit":
                break
            humidity = parse_float_in_range(raw_hum, "Humidity", 0.0, 100.0)

            raw_event = input("Special Event? (0 = No, 1 = Yes): ")
            if raw_event.strip().lower() == "exit":
                break
            event = parse_event(raw_event)

            # Prepare features in the same order as model training
            X_new = np.array([[zone, temp, humidity, event]], dtype=float)

            # Predict
            prediction = model.predict(X_new)[0]

            print(f"\nPredicted Energy Consumption for Zone_{zone}: {prediction:.2f} kWh\n")
        except Exception as e:
            print("Error:", e)
            print("Please try again. (Tip: type 'exit' to quit)\n")

    print("Goodbye!")

if __name__ == "__main__":
    main()
