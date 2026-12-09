
import csv
from pathlib import Path

# Store settings.csv in the project root
FILENAME = Path(__file__).resolve().parent.parent / "settings.csv"

# Default prices
DEFAULT_SETTINGS = {
    "Wash": 5.0,
    "Dry": 3.0,
    "Iron": 4.0,
    "Dry Clean": 10.0,
    "Express Fee": 10.0
}


def load_settings():
    settings = {}

    try:
        with open(FILENAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                settings[row["setting"]] = float(row["price"])

    except FileNotFoundError:
        settings = DEFAULT_SETTINGS.copy()
        save_settings(settings)

    return settings


def save_settings(settings):
    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["setting", "price"]
        )

        writer.writeheader()

        for name, price in settings.items():
            writer.writerow({
                "setting": name,
                "price": price
            })


if __name__ == "__main__":
    settings = load_settings()

    print("Current Settings:")
    for name, price in settings.items():
        print(f"{name}: RM{price:.2f}")

    # Test price modification
    settings["Wash"] = 6.0
    save_settings(settings)

    print("\nUpdated Wash Price:", settings["Wash"])
