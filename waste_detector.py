
import pandas as pd

def detect_energy_waste():
    data = pd.read_csv("cleaned_energy.csv")

    waste_data = data[
        (data["occupancy_count"] == 0) &
        (data["energy_kwh"] > 0)
    ]

    print("Energy Waste Detection Report")

    print("\nTotal Empty-Room Records:", len(waste_data))

    print("\nPotential Energy Waste:")
    print(waste_data[["timestamp", "building_name", "energy_kwh", "occupancy_count"]])

    print("\nBuilding-wise Potential Energy Waste:")

    building_waste = waste_data.groupby("building_name")["energy_kwh"].sum()

    print(building_waste.sort_values(ascending=False))

    print("\nTotal Potential Energy Waste:")
    print(waste_data["energy_kwh"].sum(), "kWh")


if __name__ == "__main__":
    detect_energy_waste()
