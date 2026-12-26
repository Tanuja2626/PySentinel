
# PySentinel – System & Website Monitoring Tool

## About the Project

PySentinel is a Python-based System and Website Monitoring Tool developed as part of the SkillMe Python Internship.

It monitors system health, disk space, folder size, large files, and website availability. It also provides scheduled monitoring, automatic alerts, recovery notifications, and an HTML dashboard.

## Features

### Week 1 – System Health Monitoring
- System Health Snapshot
- Disk Space Monitoring
- Folder Size Analysis
- Large File Detection

### Week 2 – Object-Oriented Monitoring
- Object-Oriented Programming (OOP)
- Configurable Monitoring Checks
- JSON Configuration
- OK, WARN, FAIL Status
- Monitoring History

### Week 3 – Website Monitoring
- Multiple Website Monitoring
- HTTP Status Code Checking
- Response Time Measurement
- Request Timeout Handling
- Network Error Handling
- Website History and CSV Reports

### Week 4 – Scheduled Monitoring and Alerts
- Continuous Scheduled Monitoring
- Configurable Monitoring Interval
- Automatic Failure Alerts
- Alert after 2 consecutive failures
- Recovery Notifications
- Alerts saved in alerts.log
- HTML Status Dashboard
- Dashboard automatically updated after each monitoring round
- Automated Testing using Pytest

## Technologies Used

- Python 3
- Requests
- Pytest
- HTML
- CSS
- JSON
- Git and GitHub

## Project Structure

```text
PySentinel/
│
├── main.py
├── checks.py
├── config.py
├── config.json
├── alerts.py
├── dashboard.py
├── test_pysentinel.py
├── monitor.py
├── website_check.py
├── history.json
├── uptime.csv
├── alerts.log
├── status.html
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Tanuja2626/PySentinel.git
cd PySentinel
```

Install dependencies:

```bash
pip install requests pytest
```

## Configuration

Update config.json to configure:

- Minimum free disk percentage
- Maximum folder size
- Maximum large file size
- Folders to monitor
- Websites to monitor

## How to Run

### Normal Monitoring

```bash
python main.py
```

### Scheduled Monitoring

Run monitoring every 60 seconds:

```bash
python main.py watch --every 60
```

Press Ctrl+C to stop monitoring.

### View Failure Summary

```bash
python main.py --summary
```

### Run Automated Tests

```bash
python -m pytest -v
```

Test Results:

```text
4 passed
```

## Dashboard

The project generates an HTML dashboard named status.html.

It displays:
- Check names
- Website URLs
- Monitoring status
- Details
- Last checked time

Open status.html in a web browser to view the dashboard.

## Alert System

PySentinel generates an alert after 2 consecutive failures.

When a failed check becomes successful again, it generates a RECOVERED notification.

All alerts are stored in alerts.log.

## Author

Python Internship Project – SkillMe

## GitHub Repository

https://github.com/Tanuja2626/PySentinel

## Project Status

Week 1 – Completed

Week 2 – Completed

Week 3 – Completed

Week 4 – Completed
