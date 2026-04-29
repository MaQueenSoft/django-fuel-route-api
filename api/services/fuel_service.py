import pandas as pd
from pathlib import Path


class FuelService:
    @staticmethod
    def load_fuel_data():
        file_path = Path("fuel-prices-for-be-assessment.csv")

        if not file_path.exists():
            raise Exception("fuel CSV file not found")

        df = pd.read_csv(file_path)

        # missing price row deleted
        df = df.dropna(subset=["Retail Price"])

        return df

    @staticmethod
    def calculate_fuel_stops(total_distance_miles):
        max_range = 500
        mpg = 10

        gallons_per_stop = max_range / mpg  # 50 gallons

        df = FuelService.load_fuel_data()

        fuel_stops = []
        current_mile = max_range

        while current_mile < total_distance_miles:
            # pick cheapest fuel station from CSV
            cheapest_station = df.loc[
                df["Retail Price"].idxmin()
            ]

            estimated_cost = round(
                gallons_per_stop * float(cheapest_station["Retail Price"]),
                2
            )

            fuel_stops.append({
                "stop_at_mile": current_mile,
                "truckstop_name": cheapest_station["Truckstop Name"],
                "city": cheapest_station["City"],
                "state": cheapest_station["State"],
                "address": cheapest_station["Address"],
                "fuel_price_per_gallon": round(
                    float(cheapest_station["Retail Price"]),
                    2
                ),
                "gallons_needed": gallons_per_stop,
                "estimated_cost": estimated_cost
            })

            current_mile += max_range

        total_fuel_cost = round(
            sum(stop["estimated_cost"] for stop in fuel_stops),
            2
        )

        return {
            "fuel_stops": fuel_stops,
            "total_fuel_cost": total_fuel_cost
        }