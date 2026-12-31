
import csv
from pathlib import Path


def remove_duplicate_alerts(alerts):

    unique_alerts = []
    seen = set()

    for alert in alerts:

        key = (
            alert["severity"],
            alert["rule"],
            alert["source_ip"],
            alert["details"]
        )

        if key not in seen:
            seen.add(key)
            unique_alerts.append(alert)

    return unique_alerts


def save_alerts(alerts):

    base_dir = Path(__file__).resolve().parent
    output_dir = base_dir / "output"

    output_dir.mkdir(exist_ok=True)

    file_path = output_dir / "alerts.csv"

    fields = [
        "severity",
        "rule",
        "source_ip",
        "details"
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(alerts)

    return file_path


def manage_alerts(alerts):

    original_count = len(alerts)

    unique_alerts = remove_duplicate_alerts(alerts)

    removed_count = original_count - len(unique_alerts)

    file_path = save_alerts(unique_alerts)

    high = sum(1 for a in unique_alerts if a["severity"] == "HIGH")
    medium = sum(1 for a in unique_alerts if a["severity"] == "MEDIUM")
    low = sum(1 for a in unique_alerts if a["severity"] == "LOW")

    print("\n========== SOC ALERT MANAGER ==========")

    print("Original alerts:", original_count)
    print("Duplicate alerts removed:", removed_count)
    print("Unique alerts:", len(unique_alerts))

    print("\nSeverity Summary")
    print("HIGH:", high)
    print("MEDIUM:", medium)
    print("LOW:", low)

    print("\nUnique Security Alerts")

    for alert in unique_alerts:

        print(
            alert["severity"],
            "|",
            alert["rule"],
            "|",
            alert["source_ip"],
            "|",
            alert["details"]
        )

    print("\nAlert file saved successfully:")
    print(file_path)

    return unique_alerts


if __name__ == "__main__":

    from log_collector import collect_logs
    from log_analyzer import analyze_logs
    from detection_rules import detect_threats

    logs = collect_logs()
    analyzed_logs = analyze_logs(logs)
    alerts = detect_threats(analyzed_logs)

    manage_alerts(alerts)
