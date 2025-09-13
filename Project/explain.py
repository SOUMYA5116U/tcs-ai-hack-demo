def explain(reason):
    mapping = {
        "Invalid Email": "User email format is wrong, update master record",
        "Bounce detected": "Mail rejected by server, confirm recipient domain",
        "SMTP Timeout": "Check SMTP config / network",
        "Attachment too large": "Compress or split report attachments"
    }
    return mapping.get(reason, "Manual investigation required")
