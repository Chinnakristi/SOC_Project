# 🛡️ SOC Detection Engineering – Security Monitoring & Threat Detection Dashboard

## 📌 Project Overview

SOC Detection Engineering is a Python-based Security Operations Center (SOC) monitoring project designed to analyze system authentication logs and network logs, identify suspicious activities, and generate security alerts.

The project uses predefined detection rules to identify potential security threats such as brute-force login attempts, invalid user access, root login activity, suspicious port connections, and repeated network connections.

It also provides a professional security monitoring dashboard to display log analysis summaries and detected alerts.

## 🎯 Project Objectives

- Collect and analyze authentication and network logs.
- Identify suspicious activities using Python detection rules.
- Detect potential security threats.
- Remove duplicate security alerts.
- Classify alerts based on severity levels.
- Generate automated security reports.
- Display security monitoring information through a dashboard.

## ⚙️ Technologies Used

- **Programming Language:** Python
- **Frontend:** HTML, CSS
- **Editor:** Visual Studio Code
- **Data Format:** LOG, CSV, TXT
- **Version Control:** Git & GitHub

## ✨ Key Features

### 1. Log Collection
Collects sample authentication logs and network connection logs from separate log files.

### 2. Log Analysis
Validates log entries and categorizes them into authentication and network events.

### 3. Threat Detection
Identifies suspicious activities using predefined detection rules:

- Brute Force Suspected
- Invalid User Attempt
- Root Login Success
- Suspicious Port Connection
- Repeated Network Connection

### 4. Alert Management
Removes duplicate alerts and classifies security alerts into High, Medium, and Low severity levels.

### 5. Security Report Generation
Automatically generates a security report containing log statistics, alert summaries, suspicious source IP addresses, and security recommendations.

### 6. Security Dashboard
Provides a visual interface for monitoring security statistics, detection rules, recent alerts, and log sources.

## 📂 Project Structure

```text
SOC-Detection-Engineering/
│
├── main.py
├── log_collector.py
├── log_analyzer.py
├── detection_rules.py
├── alert_manager.py
├── report_generator.py
├── dashboard.html
│
├── sample_logs/
│   ├── auth.log
│   └── network.log
│
└── output/
    ├── alerts.csv
    └── security_report.txt
```

## 🚀 How to Run the Project

### Prerequisites

- Python 3 installed
- Visual Studio Code

No additional Python packages are required.

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/SOC-Detection-Engineering.git
```

### Step 2: Open the Project Folder

```bash
cd SOC-Detection-Engineering
```

### Step 3: Run the Python Project

```bash
python main.py
```

### Step 4: View the Dashboard

Open `dashboard.html` in a web browser to view the security monitoring dashboard.

### Step 5: View Generated Reports

Check the `output` folder for:

- `alerts.csv`
- `security_report.txt`

## 📊 Sample Project Results

| Metric | Result |
|---|---:|
| Total Logs Analyzed | 17 |
| Unique Alerts | 7 |
| High Severity Alerts | 2 |
| Medium Severity Alerts | 5 |
| Low Severity Alerts | 0 |

## 🔐 Security Detection Examples

| Detection Rule | Severity |
|---|---|
| Brute Force Suspected | HIGH |
| Root Login Success | HIGH |
| Invalid User Attempt | MEDIUM |
| Suspicious Port Connection | MEDIUM |
| Repeated Network Connection | MEDIUM |

## 🔮 Future Enhancements

- Real-time log monitoring.
- Integration with live system logs.
- Interactive dashboard with backend connectivity.
- Email notifications for critical security alerts.
- Advanced threat detection using machine learning.
- Integration with SIEM platforms.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes using simulated sample log data. The detected IP addresses and activities do not represent verified real-world attacks. The dashboard includes illustrative visual elements and is not a production SIEM system.

## 👩‍💻 Author

**Chinni**

B.Tech – Computer Science and Engineering

**Project:** SOC Detection Engineering – Security Monitoring and Threat Detection Dashboard

---

⭐ If you find this project useful, feel free to explore and learn from it.
