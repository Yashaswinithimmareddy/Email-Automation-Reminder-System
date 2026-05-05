# Virtual Simulation Guide

As a student, you might not have access to a real company database or hundreds of employee emails. We simulate this environment safely.

## 1. Creating Dummy Data
We use the script `src/setup_data.py`. When you run this, it programmatically generates:
- `data/contacts.csv` (Simulated HR database of employees/clients)
- `data/reminders.csv` (Simulated task list or scheduling system)
- `templates/*.txt` (Standardized corporate email templates)

## 2. Dry-Run Mode (Safe Simulation)
To avoid actually emailing fake addresses (which causes bounce errors and can flag your SMTP account as spam), we use **Dry-Run Mode**.

Run:
```bash
python main.py --dry-run
```

**What it does:**
- It processes the CSVs just like the real system.
- It parses the templates and injects the personalization.
- **Instead of connecting to SMTP, it prints the final email to the terminal.**
- It logs the "success" in `logs/email_log.csv` and updates `outputs/updated_reminders.csv`.

## 3. What to Capture for GitHub
To prove the system works, capture these screenshots:
1. **The Terminal Output:** Showing the dry-run emails being generated.
2. **The Output CSV:** Showing `updated_reminders.csv` with statuses changed from "Pending" to "Sent".
3. **The Log File:** Showing `email_log.csv` with timestamps of the successful operation.

## 4. How it works in a Real Company
In a real environment:
- The CSVs would be replaced by an SQL Database or a CRM API (like Salesforce).
- The script would be hosted on a cloud server (AWS/GCP) and scheduled using `cron` or `Celery` to run every morning at 8:00 AM.
- It would use the `--send` flag to dispatch real emails via SendGrid or AWS SES instead of standard Gmail SMTP.
