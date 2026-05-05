import argparse
from src.mailer import EmailAutomationSystem

def main():
    parser = argparse.ArgumentParser(description="Email Automation & Reminder System")
    parser.add_argument("--dry-run", action="store_true", help="Run the system without sending actual emails (Simulation mode)")
    parser.add_argument("--send", action="store_true", help="Run the system and send real emails (Requires .env setup)")
    
    args = parser.parse_args()
    
    print("=========================================")
    print("  Email Automation & Reminder System     ")
    print("=========================================")
    
    if args.send:
        print("[MODE] ACTUAL SENDING - Warning: Real emails will be sent if credentials are valid.")
        system = EmailAutomationSystem(dry_run=False)
        system.process_reminders()
    elif args.dry_run:
        print("[MODE] DRY RUN - Simulating email sending (Safe mode).")
        system = EmailAutomationSystem(dry_run=True)
        system.process_reminders()
    else:
        print("Please specify a mode. Use --dry-run for simulation or --send for actual execution.")
        print("Example: python main.py --dry-run")

if __name__ == "__main__":
    main()
