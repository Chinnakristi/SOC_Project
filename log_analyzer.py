
from datetime import datetime


def analyze_logs(events):
    """
    Validate and categorize collected log events.
    """

    analyzed_events = []

    valid_types = [
        "SSH_FAILED",
        "INVALID_USER",
        "ROOT_LOGIN",
        "LOGIN_SUCCESS",
        "CONNECTION"
    ]

    for event in events:

        try:
            datetime.strptime(
                event["timestamp"],
                "%Y-%m-%d %H:%M:%S"
            )
        except (ValueError, KeyError):
            continue

        if event["event_type"] not in valid_types:
            continue

        analyzed_event = event.copy()

        analyzed_event["category"] = (
            "AUTHENTICATION"
            if event["source_file"] == "auth.log"
            else "NETWORK"
        )

        analyzed_event["analysis_status"] = "VALID"

        analyzed_events.append(analyzed_event)

    return analyzed_events


if __name__ == "__main__":
    from log_collector import collect_logs

    logs = collect_logs()
    results = analyze_logs(logs)

    print("\n========== SOC LOG ANALYSIS ==========")
    print("Total collected logs:", len(logs))
    print("Valid analyzed logs:", len(results))
    print("Invalid logs:", len(logs) - len(results))

    for event in results:
        print(
            event["timestamp"],
            "|",
            event["category"],
            "|",
            event["event_type"],
            "|",
            event["source_ip"]
        )
