import os
import pandas as pd

def create_dummy_data():
    """Generates dummy contacts and reminder data for the simulation."""
    
    # 1. Create Contacts CSV
    contacts_data = {
        "ContactID": [101, 102, 103, 104, 105],
        "Name": ["Alice Smith", "Bob Johnson", "Charlie Brown", "Diana Prince", "Evan Wright"],
        "Email": ["alice.smith@example.com", "bob.j@example.com", "charlie.b@example.com", "diana.p@example.com", "evan.w@example.com"],
        "Role": ["Software Engineer", "HR Manager", "Sales Lead", "Operations Manager", "Data Analyst"]
    }
    
    contacts_df = pd.DataFrame(contacts_data)
    contacts_df.to_csv("data/contacts.csv", index=False)
    print("✅ Created data/contacts.csv")

    # 2. Create Reminders CSV
    reminders_data = {
        "ReminderID": [1, 2, 3, 4, 5],
        "ContactID": [101, 102, 103, 104, 105],
        "ReminderType": ["Meeting", "Payment", "Follow-up", "Webinar", "Task"],
        "ScheduledTime": ["10:00 AM", "11:30 AM", "02:00 PM", "04:00 PM", "05:15 PM"],
        "Status": ["Pending", "Pending", "Pending", "Pending", "Pending"]
    }
    
    reminders_df = pd.DataFrame(reminders_data)
    reminders_df.to_csv("data/reminders.csv", index=False)
    print("✅ Created data/reminders.csv")

def create_templates():
    """Generates email templates for different reminder types."""
    
    templates = {
        "Meeting": "Hi {Name},\n\nThis is a reminder for your upcoming Meeting scheduled at {ScheduledTime}.\n\nBest Regards,\nAutomation Team",
        "Payment": "Dear {Name},\n\nFriendly reminder regarding your pending Payment. Please ensure it is completed.\n\nThank you,\nFinance Dept",
        "Follow-up": "Hello {Name},\n\nJust checking in for a quick Follow-up regarding our previous discussion.\n\nBest,\nSales Team",
        "Webinar": "Hi {Name},\n\nDon't forget, our Webinar starts at {ScheduledTime}. See you there!\n\nCheers,\nEvents Team",
        "Task": "Hi {Name},\n\nReminder: Please complete your assigned Task by end of day.\n\nRegards,\nOperations Team"
    }
    
    for template_name, content in templates.items():
        with open(f"templates/{template_name.lower()}_template.txt", "w") as f:
            f.write(content)
        print(f"✅ Created templates/{template_name.lower()}_template.txt")

if __name__ == "__main__":
    print("Initializing project data...")
    create_dummy_data()
    create_templates()
    print("Setup complete! You can now run the mailer system.")
