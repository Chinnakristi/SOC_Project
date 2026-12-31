
from pathlib import Path
from datetime import datetime


def generate_report(events, alerts):

    base_dir = Path(__file__).resolve().parent
    output_dir = base_dir / "output"

    output_dir.mkdir(exist_ok=True)

    report_path = output_dir / "security_report.txt"

    total_logs = len(events)
    total_alerts = len(alerts)

    high_alerts = sum(
        1 for alert in alerts
        if alert["severity"] == "HIGH"
    )

    medium_alerts = sum(
        1 for alert in alerts
        if alert["severity"] == "MEDIUM"
    )

    low_alerts = sum(
        1 for alert in alerts
        if alert["severity"] == "LOW"
    )

    suspicious_ips = sorted(
        set(alert["source_ip"] for alert in alerts)
    )

    report = []

    report.append("=" * 55)
    report.append("       SOC SECURITY ANALYSIS REPORT")
    report.append("=" * 55)

    report.append(
        "Generated On: " +
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    report.append("\n1. LOG ANALYSIS SUMMARY")

    report.append(f"Total logs analyzed: {total_logs}")
    report.append(f"Total unique alerts: {total_alerts}")

    report.append("\n2. ALERT SEVERITY SUMMARY")

    report.append(f"HIGH alerts: {high_alerts}")
    report.append(f"MEDIUM alerts: {medium_alerts}")
    report.append(f"LOW alerts: {low_alerts}")

    report.append("\n3. SUSPICIOUS SOURCE IP ADDRESSES")

    if suspicious_ips:
        for ip in suspicious_ips:
            report.append(f"- {ip}")
    else:
        report.append("No suspicious IP addresses detected.")

    report.append("\n4. DETECTED SECURITY EVENTS")

    for alert in alerts:

        report.append(
            f"\nSeverity: {alert['severity']}"
        )

        report.append(
            f"Detection Rule: {alert['rule']}"
        )

        report.append(
            f"Source IP: {alert['source_ip']}"
        )

        report.append(
            f"Details: {alert['details']}"
        )

    report.append("\n5. SECURITY RECOMMENDATIONS")

    recommendations = [
        "Investigate repeated failed login attempts.",
        "Verify unauthorized username attempts.",
        "Review successful root login activity.",
        "Investigate unusual network port connections.",
        "Monitor repeated connections from suspicious IPs.",
        "Maintain regular log monitoring and review."
    ]

    for recommendation in recommendations:
        report.append(f"- {recommendation}")

    report.append("\n" + "=" * 55)
    report.append("             END OF REPORT")
    report.append("=" * 55)

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(report))

    print("\n========== REPORT GENERATOR ==========")

    print("Total logs analyzed:", total_logs)
    print("Unique alerts:", total_alerts)
    print("High severity:", high_alerts)
    print("Medium severity:", medium_alerts)
    print("Low severity:", low_alerts)

    print("\nSecurity report generated successfully!")
    print("Report location:", report_path)

    return report_path


if __name__ == "__main__":

    from log_collector import collect_logs
    from log_analyzer import analyze_logs
    from detection_rules import detect_threats
    from alert_manager import remove_duplicate_alerts

    logs = collect_logs()

    analyzed_logs = analyze_logs(logs)

    detected_alerts = detect_threats(analyzed_logs)

    unique_alerts = remove_duplicate_alerts(detected_alerts)

    generate_report(analyzed_logs, unique_alerts)
