# # PySentinel – System & Website Monitor

## About
PySentinel is a Python-based monitoring tool that monitors system health and website availability. It checks disk space, folder size, large files, website status codes, and response times.

## Week 2 Features – System Monitoring
- Object-Oriented Programming (OOP)
- Disk Space Check
- Folder Size Check
- Large File Check
- JSON Configuration
- OK, WARN, FAIL Status
- Monitoring History
- Failure Summary

## Week 3 Features – Website Monitoring
- Website Uptime Checking
- Multiple Website Monitoring
- HTTP Status Code Checking
- Response Time Measurement
- Request Timeout Handling
- Network Error Handling
- JSON History Logging
- Website Summary Report

## Technologies Used
- Python 3
- Requests Library
- JSON
- OS Module
- Shutil Module
- Time Module

## Installation

Install the required library:

```bash
python -m pip install requests
```

## How to Run System Monitor

```bash
python main.py
```

## View Failure Summary

```bash
python main.py --summary
```

## How to Run Website Monitor

```bash
python website_check.py
```

## Website History

Website monitoring results are stored in:

```text
website_history.json
```

The history includes:
- Website URL
- HTTP Status Code
- Response Time
- Error Information
- Check Date and Time

## Project Structure

```text
PySentinel/
│
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── main.py
├── history.json
├── website_check.py
├── website_history.json
└── README.md
```

## Author
Python Internship – SkillMe

## Project Status
Week 2 – System Monitoring Completed  
Week 3 – Website Uptime Monitoring Completed