# Installation Guide

## 1. Python Setup
Ensure you have Python 3.8 or higher installed. 
You can download it from [python.org](https://www.python.org/downloads/).

Verify installation:
```bash
python --version
```

## 2. Setting up a Virtual Environment
It's highly recommended to use a virtual environment to avoid conflicts with other projects.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Required Libraries
Once the virtual environment is activated, install the required packages:

```bash
pip install -r requirements.txt
```

*(This will install `pandas`, `schedule`, and `python-dotenv`)*

## 4. Environment Variables Setup
To send real emails, you need an App Password from Gmail. **Never use your real Gmail password.**

1. Go to your Google Account -> Security.
2. Enable 2-Step Verification.
3. Search for "App Passwords".
4. Create a new App Password for "Mail".
5. Copy the 16-character password.

Rename `.env.example` to `.env` and fill in your details:
```
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_16_character_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

**IMPORTANT**: Make sure `.env` is listed in your `.gitignore` file before pushing to GitHub!
