
import pandas as pd

def generate_report():
    data = pd.read_csv("cleaned_energy.csv")

    building_energy = data.groupby("building_name")["energy_kwh"].sum()

    waste_data = data[
        (data["occupancy_count"] == 0) &
        (data["energy_kwh"] > 0)
    ]

    building_waste = waste_data.groupby("building_name")["energy_kwh"].sum()

    report = pd.DataFrame({
        "Total Energy (kWh)": building_energy,
        "Potential Waste (kWh)": building_waste
    }).fillna(0)

    report["Potential Waste (kWh)"] = report["Potential Waste (kWh)"].round(2)
    report["Total Energy (kWh)"] = report["Total Energy (kWh)"].round(2)

    print("UNIVERSITY CAMPUS ENERGY REPORT")
    print("\n", report)

    print("\nTotal Campus Energy:", round(data["energy_kwh"].sum(), 2), "kWh")
    print("Total Potential Waste:", round(waste_data["energy_kwh"].sum(), 2), "kWh")

    report.to_csv("energy_report.csv")

    print("\nReport saved successfully as energy_report.csv")


if __name__ == "__main__":
    generate_report()
