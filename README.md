# SOC Detection Engineering

### Security Monitoring and Threat Detection Dashboard

## Project Overview
A Python-based SOC Detection Engineering project designed to analyze authentication and network logs, detect suspicious activities, generate security alerts, and create automated security reports.

## Technologies Used
- Python
- HTML
- CSS
- Visual Studio Code

## Key Features
- Authentication and Network Log Collection
- Log Analysis and Validation
- Brute Force Attack Detection
- Invalid User Attempt Detection
- Root Login Detection
- Suspicious Port Connection Detection
- Repeated Network Connection Detection
- Duplicate Alert Removal
- Security Report Generation
- Security Monitoring Dashboard

## Project Structure
```text
SOC-Detection-Engineering/
├── main.py
├── log_collector.py
├── log_analyzer.py
├── detection_rules.py
├── alert_manager.py
├── report_generator.py
├── dashboard.html
├── sample_logs/
│   ├── auth.log
│   └── network.log
└── output/
    ├── alerts.csv
    └── security_report.txt
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

```bash
python main.py
```

5. Open `dashboard.html` in a browser to view the dashboard.

## Sample Results

| Metric | Count |
|---|---:|
| Total Logs Analyzed | 17 |
| Unique Alerts | 7 |
| High Severity | 2 |
| Medium Severity | 5 |
| Low Severity | 0 |

## Future Enhancements
- Real-time log monitoring
- Live dashboard integration
- Email security notifications
- Advanced threat detection
- SIEM platform integration

## Disclaimer
This project uses simulated sample log data for educational and demonstration purposes. It is not a production SIEM system.

## Author
Chinni

**Project Domain:** Cybersecurity | SOC | Threat Detection
