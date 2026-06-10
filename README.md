# Threat Intelligence & URL Reputation Analysis Platform

## Overview

A Python-based Threat Intelligence platform that analyzes URLs using the VirusTotal API and provides reputation-based risk assessment. The system helps security analysts identify potentially malicious URLs, classify threats, and generate automated investigation reports.

## Features

- URL Reputation Analysis using VirusTotal API
- Threat Intelligence Data Collection
- Risk Classification (Low, Medium, High)
- IOC (Indicator of Compromise) Identification
- Automated Report Generation
- Modular Python Architecture

## Technologies Used

- Python
- VirusTotal API
- Requests Library
- JSON
- Threat Intelligence Concepts

## Project Structure

```text
Threat-Intelligence-URL-Reputation-Platform
│
├── reports
│   └── url_analysis_report.txt
│
├── src
│   ├── main.py
│   ├── vt_checker.py
│   └── report_generator.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/keerthana-kzi/Threat-Intelligence-URL-Reputation-Platform.git
```

Navigate to the project:

```bash
cd Threat-Intelligence-URL-Reputation-Platform
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Open:

```text
src/vt_checker.py
```

Replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your VirusTotal API key.

## Usage

Navigate to src:

```bash
cd src
```

Run:

```bash
python main.py
```

Enter a URL when prompted:

```text
Enter URL: https://example.com
```

## Sample Output

```text
===== URL ANALYSIS REPORT =====

Malicious : 10
Suspicious: 1
Harmless  : 51
Undetected: 30

Risk Level: HIGH

Report Generated Successfully!
```

## Security Concepts Applied

- Threat Intelligence
- URL Reputation Analysis
- Indicator of Compromise (IOC) Identification
- Risk-Based Threat Classification
- Security Investigation Workflow

## Future Enhancements

- URLScan API Integration
- Domain Reputation Analysis
- IP Reputation Lookup
- PDF Report Generation
- Threat Intelligence Dashboard
- IOC Export Functionality

## Author

Keerthana M

GitHub:
https://github.com/keerthana-kzi
