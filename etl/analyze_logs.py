import json
from collections import Counter


LOG_FILE ="data/raw/cowrie.json"


def analyze_logs(file_path):
    with open(file_path, "r") as file:
        events = [json.loads(line) for line in file]

    event_counts = Counter(
        event["eventid"] for event in events
    )

    print("Total events:", len(events))
    print("\nEvents by category:")

    for event_name, count in event_counts.items():
        print(f"{event_name}: {count}")


if __name__ == "__main__":
    analyze_logs(LOG_FILE)
