import re

def check_rules(row):
    reasons = []

    # invalid email
    if not re.match(r"[^@]+@[^@]+\.[^@]+", row['user_email']):
        reasons.append("Invalid Email")

    # known error codes
    if row['error_code'] == "BOUNCE":
        reasons.append("Bounce detected")
    if row['error_code'] == "SMTP_TIMEOUT":
        reasons.append("SMTP Timeout")
    if row['error_code'] == "INVALID_EMAIL":
        reasons.append("Invalid Email ID")
    if row['attachment_size_kb'] > 10240:
        reasons.append("Attachment too large")

    return reasons
