
from pathlib import Path


def collect_logs():
    """
    Read authentication and network sample logs.
    Remove exact duplicate log entries.
    """

    base_dir = Path(__file__).resolve().parent
    log_folder = base_dir / "sample_logs"

    auth_file = log_folder / "auth.log"
    network_file = log_folder / "network.log"

    events = []
    seen_logs = set()

    # Read authentication logs
    if auth_file.exists():
        with open(auth_file, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = [x.strip() for x in line.split("|")]

                if len(parts) != 4:
                    continue

                timestamp, event_type, source_ip, username = parts

                unique_key = ("AUTH", line)

                if unique_key in seen_logs:
                    continue

                seen_logs.add(unique_key)

                events.append({
                    "timestamp": timestamp,
                    "event_type": event_type,
                    "source_ip": source_ip,
                    "username": username,
                    "destination_ip": "",
                    "port": "",
                    "source_file": "auth.log"
                })

    # Read network logs
    if network_file.exists():
        with open(network_file, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = [x.strip() for x in line.split("|")]

                if len(parts) != 5:
                    continue

                timestamp, event_type, source_ip, destination_ip, port = parts

                unique_key = ("NETWORK", line)

                if unique_key in seen_logs:
                    continue

                seen_logs.add(unique_key)

                events.append({
                    "timestamp": timestamp,
                    "event_type": event_type,
                    "source_ip": source_ip,
                    "username": "",
                    "destination_ip": destination_ip,
                    "port": port,
                    "source_file": "network.log"
                })

    return events


if __name__ == "__main__":
    logs = collect_logs()

    print("\n========== SOC LOG COLLECTION ==========")
    print("Total unique logs collected:", len(logs))
    print("Duplicate log entries removed successfully.")

    for event in logs:
        print(event)
