from log_collector import collect_logs
from log_analyzer import analyze_logs
from detection_rules import detect_threats
from alert_manager import manage_alerts
from report_generator import generate_report


def main():

    print("\n====================================")
    print("  SOC DETECTION ENGINEERING SYSTEM")
    print("====================================")

    print("\nStep 1: Collecting logs...")
    logs = collect_logs()
    print("Total logs collected:", len(logs))

    print("\nStep 2: Analyzing logs...")
    analyzed_logs = analyze_logs(logs)
    print("Total logs analyzed:", len(analyzed_logs))

    print("\nStep 3: Detecting security threats...")
    detected_alerts = detect_threats(analyzed_logs)
    print("Total alerts detected:", len(detected_alerts))

    print("\nStep 4: Managing alerts...")
    unique_alerts = manage_alerts(detected_alerts)

    print("\nStep 5: Generating security report...")
    generate_report(analyzed_logs, unique_alerts)

    print("\n====================================")
    print("  SOC PROJECT COMPLETED SUCCESSFULLY")
    print("====================================")


if __name__ == "__main__":
    main()