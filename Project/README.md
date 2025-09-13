# AI-based Proactive Email & Report Delivery Monitor

## Project Overview
This project is an **AI-powered monitoring system** for email activity.  
It detects anomalous email behavior, applies rule-based flags, calculates user risk scores, and provides **interactive dashboard visualizations** with **CSV/PDF report export**.  

The system aims to **proactively monitor emails** and notify administrators of potential risks or unusual patterns.

---

## Features
- **Raw Logs Display:** View the latest email logs.  
- **Rule-based Flagging:** Automatically flag users violating predefined rules.  
- **Explainability:** "Why flagged?" column explains the reason behind each flag.  
- **Anomaly Detection:** Identify anomalous users based on unusual email activity.  
- **Email Volume Trends:** Line chart showing daily email volume per user.  
- **Anomaly Spike Visualization:** Bar chart highlighting spikes in flagged users.  
- **Risk Scoring:** Assign scores to users based on rule violations and anomalies.  
- **Top Users Dashboard:** Highlight the top risky users with interactive bar charts.  
- **Alerts Simulation:** Send email alerts for anomalous users or rule violations (simulated in console).  
- **Reports Export:** Download flagged results as **CSV** or **PDF** directly from the browser.

---

## Folder Structure
tcs-ai-hack/
└─ Project/
├─ app.py
├─ ingest.py
├─ rules.py
├─ anomaly.py
├─ alert.py
├─ explain.py
├─ requirements.txt
└─ data/
└─ synthetic_logs.csv


---

## Technology Stack
- **Python 3.x**  
- **Streamlit** → Interactive Dashboard  
- **Pandas / NumPy** → Data manipulation  
- **Plotly** → Interactive visualizations  
- **ReportLab** → PDF report generation  
- **GitHub** → Repository & Version Control  

---

## How to Run Locally
1. Clone the repository:  
```bash
git clone <your_repo_url>
cd tcs-ai-hack/Project
Install dependencies:


py -m pip install -r requirements.txt
Run the Streamlit app:


py -m streamlit run app.py
Open the browser to interact with the dashboard (default: http://localhost:8501).

Screenshots / Demo
## Dashboard Screenshot
![Dashboard](screenshots/dashboard.png)

## Email Volume Trend
![Email Trend](screenshots/email_trend.png)

## Anomaly Spikes
![Anomalies](screenshots/anomaly_spikes.png)

## Risky Score
![Risky Score](screenshots/risk_score.png)

## Top Risky Users
![Top Users](screenshots/top5_risky.png)



Future Enhancements
Automated email alerts instead of simulated console messages.

Advanced anomaly detection using ML models.

PDF report styling (highlight top users, color-coded risk scores).

Deployment on cloud (Heroku / AWS / Streamlit Cloud) for live demo.

Author
Soumya Ranjan Sahoo
TCS | AI & Data Engineering Enthusiast
