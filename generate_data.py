#In this part, I am generating two custom datasets 1.Users.csv, 2.speed_records.csv
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

# Dataset configuration
NUM_USERS = 20
RECORDS_PER_USER = 100
RANDOM_SEED = 42

random.seed(RANDOM_SEED)


def generate_users():
    """Generate fake user information."""

    users = []

    for i in range(1, NUM_USERS + 1):
        users.append({
            "user_id": f"U{i:03d}",
            "user_name": f"User_{i}",
            "city": random.choice([
                "Delhi", "Mumbai", "Bangalore",
                "Chennai", "Pune", "Hyderabad"
            ])
        })

    return users


def generate_speed_records(users):
    """Generate timestamped speed events for each user."""

    records = []
    start_time = datetime.now() - timedelta(days=7)

    for user in users:
        current_time = start_time

        for _ in range(RECORDS_PER_USER):

            current_time += timedelta(
                seconds=random.randint(10, 300)
            )

            speed = round(random.uniform(10, 120), 2)

            records.append({
                "user_id": user["user_id"],
                "timestamp": current_time.isoformat(),
                "speed_kmh": speed
            })

    records.sort(key=lambda x: x["timestamp"])

    return records

def save_csv(filename, data):
    """Save generated records into CSV."""

    file_path = DATA_DIR / filename

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=data[0].keys()
        )

        writer.writeheader()
        writer.writerows(data)

    print(f"Generated: {file_path}")


def main():
    users = generate_users()
    speed_records = generate_speed_records(users)

    save_csv("users.csv", users)
    save_csv("speed_records.csv", speed_records)

    print("\nDataset generation completed!")
    print(f"Total users: {len(users)}")
    print(f"Total speed records: {len(speed_records)}")


if __name__ == "__main__":
    main()
