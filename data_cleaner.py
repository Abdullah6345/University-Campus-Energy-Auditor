
import pandas as pd
import re

def clean_energy_data(data):

    original_rows = len(data)

    data["timestamp"] = data["timestamp"].astype(str).str.strip()
    data["building_id"] = data["building_id"].astype(str).str.strip()
    data["meter_id"] = data["meter_id"].astype(str).str.strip()

    building_pattern = r"^[A-Z]{3}\d{2}$"
    meter_pattern = r"^MTR\d{4}$"
    timestamp_pattern = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$"

    data = data[
        data["building_id"].apply(lambda x: bool(re.fullmatch(building_pattern, x)))
    ]

    data = data[
        data["meter_id"].apply(lambda x: bool(re.fullmatch(meter_pattern, x)))
    ]

    data = data[
        data["timestamp"].apply(lambda x: bool(re.fullmatch(timestamp_pattern, x)))
    ]

    data["timestamp"] = pd.to_datetime(data["timestamp"], errors="coerce")
    data = data.dropna(subset=["timestamp"])

    data = data.drop_duplicates(subset=["timestamp"], keep="first")

    building_names = {
        "ENG01": "Engineering Block",
        "LAB02": "Computer Lab",
        "LIB03": "University Library",
        "HOS04": "Boys Hostel",
        "HOS05": "Girls Hostel",
        "ADM06": "Administration Block"
    }

    data["building_name"] = data["building_id"].map(building_names)

    data["energy_kwh"] = pd.to_numeric(data["energy_kwh"], errors="coerce")
    data["occupancy_count"] = pd.to_numeric(data["occupancy_count"], errors="coerce")

    data["energy_kwh"] = data["energy_kwh"].fillna(data["energy_kwh"].median())
    data["occupancy_count"] = data["occupancy_count"].fillna(
        data["occupancy_count"].median()
    )

    data["energy_kwh"] = data["energy_kwh"].clip(lower=0, upper=200)
    data["occupancy_count"] = data["occupancy_count"].clip(lower=0)

    data["occupied"] = data["occupancy_count"].apply(
        lambda x: "Yes" if x > 0 else "No"
    )

    data = data.reset_index(drop=True)

    print("Data cleaning completed!")
    print("Original Rows:", original_rows)
    print("Cleaned Rows:", len(data))
    print("Removed Rows:", original_rows - len(data))
    print("\nMissing Values:")
    print(data.isnull().sum())

    data.to_csv("cleaned_energy.csv", index=False)

    print("\nCleaned data saved as cleaned_energy.csv")

    return data


if __name__ == "__main__":
    energy_data = pd.read_csv("campus_energy.csv")
    clean_energy_data(energy_data)
