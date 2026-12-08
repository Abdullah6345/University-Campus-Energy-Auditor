
import pandas as pd

def analyze_energy():
    data = pd.read_csv("cleaned_energy.csv")

    building_energy = data.groupby("building_name")["energy_kwh"].sum()

    building_energy = building_energy.sort_values(ascending=False)

    print("Building-wise Energy Consumption")
    print(building_energy)

    print("\nHighest Energy Consuming Building:")
    print(building_energy.idxmax())

    print("\nTotal Campus Energy Consumption:")
    print(data["energy_kwh"].sum(), "kWh")

    print("\nAverage Energy Consumption:")
    print(data["energy_kwh"].mean(), "kWh")


if __name__ == "__main__":
    analyze_energy()
