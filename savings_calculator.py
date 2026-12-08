
import pandas as pd

def calculate_savings():
    data = pd.read_csv("cleaned_energy.csv")

    total_energy = data["energy_kwh"].sum()

    print("Campus Energy Savings Calculator")
    print("\nCurrent Total Energy:", round(total_energy, 2), "kWh")

    percentage = float(input("\nEnter Energy Reduction Percentage (1-100): "))

    if percentage < 1 or percentage > 100:
        print("Please enter a percentage between 1 and 100.")
        return

    saved_energy = total_energy * percentage / 100
    remaining_energy = total_energy - saved_energy

    print("\nEnergy Reduction:", percentage, "%")
    print("Estimated Energy Saved:", round(saved_energy, 2), "kWh")
    print("Remaining Energy Consumption:", round(remaining_energy, 2), "kWh")


if __name__ == "__main__":
    calculate_savings()
