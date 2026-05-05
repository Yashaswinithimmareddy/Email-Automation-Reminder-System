# Implementation Plan

## Phase 1: Setup
- **What to do**: Install Python and required libraries (`pandas`, `python-dotenv`, `schedule`).
- **Why**: These libraries form the backbone of our data handling, environment security, and task scheduling.
- **Expected Output**: A working Python environment.
- **Common Mistakes**: Installing libraries globally instead of inside a virtual environment.

## Phase 2: Project Folder Creation
- **What to do**: Setup `data/`, `templates/`, `src/`, `outputs/`, `logs/`, and `docs/`.
- **Why**: Keeps code modular, professional, and easy to navigate for recruiters viewing your GitHub.
- **Expected Output**: Clean folder structure.
- **Common Mistakes**: Putting all files in the root directory.

## Phase 3: Contact CSV Creation
- **What to do**: Create `contacts.csv` and `reminders.csv` with dummy data using `setup_data.py`.
- **Why**: Simulates an actual company database.
- **Expected Output**: Two CSV files populated with realistic names, emails, and roles.
- **Common Mistakes**: Leaving blank rows in the CSV.

## Phase 4: Email Template Creation
- **What to do**: Write .txt templates with placeholders like `{Name}`.
- **Why**: Allows one script to send highly personalized messages to hundreds of people.
- **Expected Output**: `meeting_template.txt`, `payment_template.txt`, etc.
- **Common Mistakes**: Using the wrong variable names inside `{}` braces.

## Phase 5: SMTP Configuration
- **What to do**: Create a `.env` file to hold the email and App Password safely.
- **Why**: Hardcoding passwords in scripts is a massive security risk, especially when uploading to GitHub.
- **Expected Output**: An ignored `.env` file and a pushed `.env.example` file.
- **Common Mistakes**: Uploading `.env` to GitHub.

## Phase 6: Email Personalization
- **What to do**: Use Python string formatting to inject CSV data into the templates.
- **Why**: Makes the emails feel personal and increases response rates.
- **Expected Output**: A fully constructed email body string.
- **Common Mistakes**: Trying to format a variable that doesn't exist in the CSV.

## Phase 7: Reminder Scheduling
- **What to do**: Process the data using Pandas to find `Status == "Pending"`.
- **Why**: Ensures we only send emails to those who haven't received them yet.
- **Expected Output**: A filtered DataFrame of pending reminders.
- **Common Mistakes**: Forgetting to update the status to "Sent" after sending.

## Phase 8: Email Sending
- **What to do**: Use `smtplib` to connect to Gmail and dispatch the messages, OR use a Dry-Run mode.
- **Why**: To actually deliver the value of the project. Dry-run allows safe testing without spamming real inboxes.
- **Expected Output**: Emails in the recipient's inbox or simulated terminal output.
- **Common Mistakes**: Port 587 blocked by firewall, or using standard password instead of App Password.

## Phase 9: Logging and Report Generation
- **What to do**: Write successful and failed attempts to `logs/email_log.csv`.
- **Why**: Vital for Operations and HR teams to track who was contacted and who bounced.
- **Expected Output**: A CSV file with Timestamp, Contact, Status, and Error.
- **Common Mistakes**: Overwriting the log file instead of appending to it.

## Phase 10: GitHub Upload
- **What to do**: Push code, documentation, and screenshots to a public repository.
- **Why**: Acts as your proof of work for recruiters and interviewers.
- **Expected Output**: A professional GitHub page with a rich README.
- **Common Mistakes**: Forgetting the `.gitignore` and leaking credentials or environment folders.
