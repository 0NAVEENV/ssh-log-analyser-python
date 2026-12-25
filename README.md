<div align="center">

<img src="./image.png" alt="SSH Security Log Analyzer Banner" width="100%" />

# 🛡️ SSH Security Log Analyzer

**Client-Side SOC Utility & Python CLI for Brute-Force Detection**


</div>

---

> [!IMPORTANT]
> **Zero Server Uploads**: This application runs entirely on your local machine. Log parsing is handled entirely in memory within your browser via `FileReader` and JavaScript—your system authentication logs never leave your device.

---

## ⚡ Features

- **100% Client-Side & Private**: In-browser log reading via the HTML5 `FileReader` API. Zero telemetry, zero analytics, zero server overhead.
- **Regex-Powered Extraction**: Accurate IP-pattern parsing designed specifically for `Failed password` SSH authentication sequences.
- **Adjustable Threat Scoring**: Custom thresholds to classify threat vectors:
  - <span style="color:#ff4d8d">🔴 **High Risk**</span>: Repeated brute-force pattern detection.
  - <span style="color:#fbbf24">🟡 **Suspicious**</span>: Low-frequency anomalies.
  - <span style="color:#34d399">🟢 **Normal**</span>: Minor authentication failures / accidental typos.
- **Dynamic Report Generation**: Download structured, space-aligned audit summaries (`report.txt`) instantly.
- **Companion CLI Script**: Modular Python 3 utility (`log_analyser.py`) for automated security audits directly from the terminal.

---


</div>

---
A lightweight, client-side web utility (with a companion Python CLI script) that parses SSH authentication logs, detects brute-force login patterns, ranks suspicious IPv4 addresses, and exports formatted security reports.


## Features
- **100% Local & Private:** All log parsing runs inside the browser via `FileReader`—no data is uploaded to any server.
- **Regex IPv4 Extraction:** Filters `Failed password` events and extracts source IP addresses using Regular Expressions.
- **Custom Alert Thresholds:** Adjust High Risk and Suspicious attempt counts on the fly.
- **Report Export:** Download a clean, aligned `report.txt` summary with one click.
- **Companion CLI Script:** Includes `log_analyser.py` for running the same analysis directly in the terminal.
## Project Structure

- **ssh-log-analyzer/**
  - [`index.html`](./index.html) — Client-side glassmorphism web app (HTML/CSS/JS)
  - [`log_analyser.py`](./log_analyser.py) — Companion Python CLI utility
  - [`sample_auth.log`](./sample_auth.log) — Dummy SSH auth logs for testing
  - [`report.txt`](./report.txt) — Sample generated security report
  - [`image.png`](./image.png) — README banner
  - [`README.md`](./README.md) — Documentation```
## Tech Stack
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Client-Side](https://img.shields.io/badge/Privacy-100%25_Local-5932e6?style=for-the-badge)

## How to Use
1. Open the live demo link (or open `index.html` directly in your browser).
2. Upload a `.log` / `.txt` file (such as `sample_auth.log`) or paste raw SSH log lines.
3. Adjust the **High Risk** and **Suspicious** thresholds if needed.
4. Click **Analyze Log** to view the summary metrics and ranked IP table.
5. Click **Download report.txt** to save the results.

### Running the Python CLI Version
```bash
python3 log_analyser.py
### 3. Push Your Files from Ubuntu Terminal
Open the terminal inside your `PROJECT_1` folder (`~/PROJECTS/PROJECT_1`) and run these commands one by one:

```bash
# 1. Initialize Git in your project folder
git init

# 2. Stage all your files (index.html, log_analyser.py, sample_auth.log, README.md)
git add .

# 3. Create your first commit
git commit -m "Initial commit: SSH Security Log Analyzer web app and CLI"
# 4. Rename the default branch to main
git branch -M main

# 5. Connect to your GitHub repo (replace <your-username> with your actual username)
git remote add origin https://github.com/<your-username>/ssh-log-analyzer.git

# 6. Push your code to GitHub
git push -u origin main
