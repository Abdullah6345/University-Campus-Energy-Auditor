
import pandas as pd

def load_energy_data(file_path="campus_energy.csv"):
    try:
        data = pd.read_csv(file_path)

        print("Dataset loaded successfully!")
        print("Total Rows:", len(data))
        print("Total Columns:", len(data.columns))
        print("\nColumn Names:")
        print(data.columns.tolist())

        print("\nFirst 5 Records:")
        print(data.head())

        return data

    except FileNotFoundError:
        print("Error: CSV file not found!")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    load_energy_data()
