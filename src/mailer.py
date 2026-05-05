import os
import smtplib
import pandas as pd
from email.message import EmailMessage
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class EmailAutomationSystem:
    def __init__(self, dry_run=True):
        self.dry_run = dry_run
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.sender_password = os.getenv("SENDER_PASSWORD")
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.log_file = "logs/email_log.csv"
        
        # Create log file if it doesn't exist
        if not os.path.exists(self.log_file):
            pd.DataFrame(columns=["Timestamp", "ContactID", "Email", "ReminderType", "Status", "Error"]).to_csv(self.log_file, index=False)

    def load_data(self):
        """Loads contacts and reminders from CSV files."""
        try:
            self.contacts_df = pd.read_csv("data/contacts.csv")
            self.reminders_df = pd.read_csv("data/reminders.csv")
            print(f"Loaded {len(self.contacts_df)} contacts and {len(self.reminders_df)} reminders.")
            return True
        except FileNotFoundError:
            print("❌ Error: Contacts or Reminders CSV not found. Please run setup_data.py first.")
            return False

    def load_template(self, reminder_type):
        """Loads the email template based on reminder type."""
        template_path = f"templates/{reminder_type.lower()}_template.txt"
        try:
            with open(template_path, "r") as file:
                return file.read()
        except FileNotFoundError:
            print(f"❌ Error: Template not found at {template_path}")
            return None

    def log_action(self, contact_id, email, reminder_type, status, error_msg="None"):
        """Logs the email sending result to a CSV file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = pd.DataFrame([{
            "Timestamp": timestamp,
            "ContactID": contact_id,
            "Email": email,
            "ReminderType": reminder_type,
            "Status": status,
            "Error": error_msg
        }])
        log_entry.to_csv(self.log_file, mode='a', header=False, index=False)

    def send_email(self, recipient_email, subject, body):
        """Sends an email using SMTP or simulates it in dry-run mode."""
        if self.dry_run:
            print(f"\n[DRY RUN] Would send email to: {recipient_email}")
            print(f"[DRY RUN] Subject: {subject}")
            print(f"[DRY RUN] Body:\n{body}\n{'-'*40}")
            return True, "None"

        if not self.sender_email or not self.sender_password:
            return False, "Missing SMTP credentials"

        try:
            msg = EmailMessage()
            msg.set_content(body)
            msg['Subject'] = subject
            msg['From'] = self.sender_email
            msg['To'] = recipient_email

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            return True, "None"
        except Exception as e:
            return False, str(e)

    def process_reminders(self):
        """Processes all pending reminders and sends personalized emails."""
        if not self.load_data():
            return
            
        merged_df = pd.merge(self.reminders_df, self.contacts_df, on="ContactID")
        pending_reminders = merged_df[merged_df["Status"] == "Pending"]
        
        if pending_reminders.empty:
            print("No pending reminders found.")
            return

        print(f"\nProcessing {len(pending_reminders)} reminders...")
        
        success_count = 0
        failed_count = 0

        for index, row in pending_reminders.iterrows():
            template_text = self.load_template(row["ReminderType"])
            
            if not template_text:
                self.log_action(row["ContactID"], row["Email"], row["ReminderType"], "Failed", "Template Missing")
                failed_count += 1
                continue

            # Personalize the email body
            personalized_body = template_text.format(
                Name=row["Name"],
                ScheduledTime=row["ScheduledTime"]
            )
            subject = f"Reminder: {row['ReminderType']} Notification"

            # Send Email
            success, error_msg = self.send_email(row["Email"], subject, personalized_body)

            if success:
                self.log_action(row["ContactID"], row["Email"], row["ReminderType"], "Success")
                # Update status in dataframe
                self.reminders_df.at[index, "Status"] = "Sent"
                success_count += 1
                print(f"✅ Sent {row['ReminderType']} reminder to {row['Name']} ({row['Email']})")
            else:
                self.log_action(row["ContactID"], row["Email"], row["ReminderType"], "Failed", error_msg)
                failed_count += 1
                print(f"❌ Failed to send {row['ReminderType']} reminder to {row['Name']}: {error_msg}")

        # Save updated statuses
        self.reminders_df.to_csv("outputs/updated_reminders.csv", index=False)
        print(f"\nCompleted! Success: {success_count}, Failed: {failed_count}")
        print("Updated reminders saved to outputs/updated_reminders.csv")
        print("Logs saved to logs/email_log.csv")

