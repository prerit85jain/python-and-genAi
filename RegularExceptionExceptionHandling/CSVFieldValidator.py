import re

def validate_emails(emails):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    for email in emails:
        try:
            if re.match(pattern, email):
                print("Valid:", email)
            else:
                raise ValueError("Invalid email format")
        except Exception:
            print("Invalid:", email)

emails = ["alex@corp.com", "wrong.email@"]
validate_emails(emails)