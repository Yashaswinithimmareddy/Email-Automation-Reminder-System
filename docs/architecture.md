# Project Architecture

## Data Flow Diagram

```text
[ Input Layer ]                 [ Processing Layer ]                [ Output Layer ]
      │                                 │                                 │
      ├──> contacts.csv                 │                                 ├──> email_log.csv (Logs)
      ├──> reminders.csv   ──────────>  │ EmailAutomationSystem  ────────>│
      ├──> .txt Templates               │ (mailer.py)                     ├──> updated_reminders.csv
      └──> .env (Credentials)           │                                 └──> Terminal UI/Output
                                        └──> smtplib (SMTP Server)
```

## Explanation of Data Flow

1. **Input Phase:**
   - The system reads `contacts.csv` to get target details (Name, Email).
   - It reads `reminders.csv` to find who needs to be contacted (ScheduledTime, Type, Status).
   - It loads the corresponding `.txt` template from the `templates/` folder based on the ReminderType.
   - It securely loads SMTP credentials from the `.env` file using `python-dotenv`.

2. **Processing Phase:**
   - The system merges the contacts and reminders data.
   - It filters for reminders where `Status == 'Pending'`.
   - It parses the text templates and replaces placeholders like `{Name}` and `{ScheduledTime}` with actual data from the CSV.
   - It establishes a secure connection to the SMTP server (e.g., Gmail) using TLS.

3. **Output Phase:**
   - Emails are dispatched to the recipients.
   - If an email is sent successfully, it logs "Success" to `logs/email_log.csv` and updates the reminder status to "Sent".
   - If an email fails, it logs "Failed" along with the error message.
   - The updated reminder statuses are saved to `outputs/updated_reminders.csv`.
