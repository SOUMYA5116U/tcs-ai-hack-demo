import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from ingest import load_logs
from rules import check_rules
from anomaly import detect_anomalies
from alert import send_alert
from explain import explain

st.title("AI-based Proactive Email & Report Delivery Monitor")

# ================================
# Load Data
# ================================
df = load_logs()
st.subheader("Raw Logs")
st.dataframe(df.head(20))

# ================================
# Rule-based Flags & Explain
# ================================
df['flags'] = df.apply(check_rules, axis=1)
df['why_flagged'] = df['flags'].apply(lambda x: [explain(r) for r in x] if isinstance(x, list) else [])
flagged = df[df['flags'].str.len() > 0]

st.subheader("Rule-based Flags")
st.dataframe(flagged)

# ================================
# Anomaly Detection
# ================================
st.subheader("Anomalous Users")
anomalous_users = detect_anomalies(df)
st.json(anomalous_users)

# ================================
# Email Volume Trends
# ================================
st.subheader("Email Volume per User per Day")
df['date'] = pd.to_datetime(df['timestamp']).dt.date
email_trends = df.groupby(['user_id','date']).size().reset_index(name='email_count')
fig_trend = px.line(email_trends, x='date', y='email_count', color='user_id',
                    title="Email Volume per User per Day")
st.plotly_chart(fig_trend)

# Highlight anomaly spikes
st.subheader("Anomaly Spikes Visualization")
anomaly_df = df[df['user_id'].isin(anomalous_users)]
anomaly_trends = anomaly_df.groupby(['user_id','date']).size().reset_index(name='email_count')
fig_anomaly = px.bar(anomaly_trends, x='date', y='email_count', color='user_id',
                     title="Anomalous Email Spikes per User")
st.plotly_chart(fig_anomaly)

# ================================
# Risk Scoring
# ================================
def calculate_risk_score(df, anomalous_users):
    scores = {}
    for idx, row in df.iterrows():
        user = row['user_id']
        flags_count = len(row['flags']) if isinstance(row['flags'], list) else 0
        score = flags_count * 10
        if user in anomalous_users:
            score += 30
        scores[user] = scores.get(user, 0) + score
    risk_df = pd.DataFrame(scores.items(), columns=["user_id", "risk_score"])
    risk_df = risk_df.sort_values(by="risk_score", ascending=False)
    return risk_df

st.subheader("User Risk Scores")
risk_df = calculate_risk_score(df, anomalous_users)
st.dataframe(risk_df)

st.subheader("Top 5 Risky Users")
top5 = risk_df.head(5)
fig_top5 = px.bar(top5, x="user_id", y="risk_score", color="risk_score",
                  title="Top 5 Users with Highest Risk Score")
st.plotly_chart(fig_top5)

# ================================
# Alerts
# ================================
def send_email_alert(users):
    import smtplib
    from email.mime.text import MIMEText
    sender = "alert@system.com"
    receiver = "admin@system.com"
    subject = "🚨 Anomalous Users Detected"
    body = f"The following users have been flagged as anomalous:\n\n{', '.join(users)}"
    msg = MIMEText(body)
    msg['From'] = sender
    msg['To'] = receiver
    msg['Subject'] = subject
    print("=== ALERT EMAIL ===")
    print(msg.as_string())
    print("===================")
    return True

if st.button("Send Alerts", key="alert_btn"):
    for idx, row in flagged.iterrows():
        for r in row['flags']:
            send_alert(row['user_id'], explain(r))
    success = send_email_alert(anomalous_users)
    if success:
        st.success("✅ Alerts simulated (check console logs)")
    else:
        st.error("❌ Failed to send alerts")

# ================================
# Reports Export (CSV + PDF)
# ================================
st.subheader("Download Reports")

# CSV Download
csv_data = flagged.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download CSV Report",
    data=csv_data,
    file_name='flagged_report.csv',
    mime='text/csv'
)

# PDF Download
def generate_pdf(df):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Flagged Users Report")
    c.setFont("Helvetica", 12)
    y = height - 80
    for idx, row in df.iterrows():
        text = f"User: {row['user_id']} | Flags: {row['flags']} | Why: {row['why_flagged']}"
        c.drawString(50, y, text)
        y -= 20
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 12)
            y = height - 50
    c.save()
    buffer.seek(0)
    return buffer

pdf_buffer = generate_pdf(flagged)
st.download_button(
    label="Download PDF Report",
    data=pdf_buffer,
    file_name="flagged_report.pdf",
    mime="application/pdf"
)
