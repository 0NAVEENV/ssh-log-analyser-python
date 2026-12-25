![SSH Security Log Analyzer Preview](./image.png)
# SSH Security Log Analyzer

A lightweight, client-side web utility (with a companion Python CLI script) that parses SSH authentication logs, detects brute-force login patterns, ranks suspicious IPv4 addresses, and exports formatted security reports.

**Live Demo:** https://<your-username>.github.io/ssh-log-analyzer/

## Features
- **100% Local & Private:** All log parsing runs inside the browser via `FileReader`—no data is uploaded to any server.
- **Regex IPv4 Extraction:** Filters `Failed password` events and extracts source IP addresses using Regular Expressions.
- **Custom Alert Thresholds:** Adjust High Risk and Suspicious attempt counts on the fly.
- **Report Export:** Download a clean, aligned `report.txt` summary with one click.
- **Companion CLI Script:** Includes `log_analyser.py` for running the same analysis directly in the terminal.

## Tech Stack
- **Web App:** HTML5, CSS3 (Glassmorphism UI), Vanilla JavaScript
- **CLI Script:** Python 3 (`re` module)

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