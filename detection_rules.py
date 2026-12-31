
from collections import Counter


def detect_threats(events):

    alerts = []

    failed_logins = Counter()
    network_connections = Counter()

    # Count failed login attempts by IP
    for event in events:

        if event["event_type"] == "SSH_FAILED":
            failed_logins[event["source_ip"]] += 1

    # Brute-force detection
    for ip, count in failed_logins.items():

        if count >= 5:

            alerts.append({
                "severity": "HIGH",
                "rule": "BRUTE_FORCE_SUSPECTED",
                "source_ip": ip,
                "details": f"{count} failed login attempts detected"
            })

    # Authentication detection
    for event in events:

        event_type = event["event_type"]
        ip = event["source_ip"]

        if event_type == "INVALID_USER":

            alerts.append({
                "severity": "MEDIUM",
                "rule": "INVALID_USER_ATTEMPT",
                "source_ip": ip,
                "details": f"Invalid username: {event['username']}"
            })

        elif event_type == "ROOT_LOGIN":

            alerts.append({
                "severity": "HIGH",
                "rule": "ROOT_LOGIN_SUCCESS",
                "source_ip": ip,
                "details": "Successful root login requires investigation"
            })

    # Network connection counting
    for event in events:

        if event["event_type"] == "CONNECTION":

            key = (
                event["source_ip"],
                event["port"]
            )

            network_connections[key] += 1

    # Suspicious port detection
    for event in events:

        if event["event_type"] != "CONNECTION":
            continue

        port = event["port"]
        ip = event["source_ip"]

        if port in ["23", "8080"]:

            alerts.append({
                "severity": "MEDIUM",
                "rule": "SUSPICIOUS_PORT_CONNECTION",
                "source_ip": ip,
                "details": f"Connection observed on port {port}"
            })

    # Repeated connection detection
    for (ip, port), count in network_connections.items():

        if count >= 3:

            alerts.append({
                "severity": "MEDIUM",
                "rule": "REPEATED_NETWORK_CONNECTION",
                "source_ip": ip,
                "details": f"{count} connections observed on port {port}"
            })

    return alerts


if __name__ == "__main__":

    from log_collector import collect_logs
    from log_analyzer import analyze_logs

    logs = collect_logs()
    analyzed = analyze_logs(logs)

    alerts = detect_threats(analyzed)

    print("\n========== DETECTION RESULTS ==========")
    print("Total suspicious alerts:", len(alerts))

    for alert in alerts:

        print(
            alert["severity"],
            "|",
            alert["rule"],
            "|",
            alert["source_ip"],
            "|",
            alert["details"]
        )
