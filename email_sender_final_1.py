#!/usr/bin/env python3
"""
Bulk Email Sender with Resume Attachment
Sends emails to multiple HR addresses with your resume
"""

import csv
import smtplib
import re
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email.utils import formatdate
from email import encoders
import time
import os

# ============= CONFIGURATION =============
SENDER_EMAIL = "manikantasaini07@gmail.com"
SENDER_PASSWORD = "qvjy kbvw sldf zvpl"

# YOUR FILE PATHS (CORRECT FOR YOUR SYSTEM)
CSV_PATH = r"C:\Users\mani0\Downloads\hr mails.csv"
RESUME_PATH = r"C:\Users\mani0\OneDrive\Desktop\ANTS\Manikanta_Saini_DevOps_Engineer_Resume.pdf"

# Email subject and body
SUBJECT = "DevOps Engineer - Application for Opportunity"
BODY = """Hello,

I am writing to express my strong interest in DevOps Engineer positions in your organization.

With 3+ years of experience in designing and implementing CI/CD pipelines, infrastructure automation, and cloud-native solutions, I am confident in my ability to contribute significantly to your team.

My expertise includes:
• AWS & Azure cloud platforms
• Kubernetes & Docker containerization
• CI/CD pipelines (Jenkins, GitHub Actions)
• Infrastructure as Code (Terraform, Ansible)
• Monitoring & Logging (Prometheus, Grafana, CloudWatch)

I am particularly interested in roles that leverage my experience with AWS, Kubernetes, and DevOps automation. I believe my technical skills and experience align well with your requirements.

Please find my resume attached for your review. I would welcome the opportunity to discuss how I can contribute to your team.

Thank you for considering my application. I look forward to hearing from you.

Best regards,
Manikanta Saini
+91 9916220127
manikantasaini07@gmail.com
"""

# ============= EMAIL VALIDATION =============
def is_valid_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# ============= CHECK FILES EXIST =============
def check_files():
    """Check if CSV and Resume files exist"""
    print("\n📁 Checking files...")
    
    csv_exists = os.path.exists(CSV_PATH)
    resume_exists = os.path.exists(RESUME_PATH)
    
    if csv_exists:
        print(f"✅ CSV file found: {CSV_PATH}")
    else:
        print(f"❌ CSV file not found: {CSV_PATH}")
    
    if resume_exists:
        print(f"✅ Resume file found: {RESUME_PATH}")
    else:
        print(f"❌ Resume file not found: {RESUME_PATH}")
    
    return csv_exists and resume_exists

# ============= EXTRACT EMAILS =============
def extract_emails_from_csv(csv_file):
    """Extract and clean email addresses from CSV"""
    emails = []
    
    # Try different encodings
    encodings = ['utf-8-sig', 'latin-1', 'iso-8859-1', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(csv_file, 'r', encoding=encoding) as file:
                reader = csv.reader(file)
                for row in reader:
                    if row:
                        text = row[0]
                        # Remove numbering (e.g., "2. email@domain.com")
                        text = re.sub(r'^\d+\.\s*', '', text)
                        
                        # Find all emails in the line
                        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
                        found_emails = re.findall(email_pattern, text)
                        
                        for email in found_emails:
                            email = email.strip()
                            if is_valid_email(email):
                                emails.append(email)
            
            print(f"✅ Successfully read CSV with {encoding} encoding")
            return list(set(emails))  # Remove duplicates
        
        except (UnicodeDecodeError, Exception) as e:
            continue
    
    print("❌ Could not read CSV file with any encoding")
    return []

# ============= SEND EMAILS =============
def send_email(sender, password, recipient, subject, body, attachment_path):
    """Send a single email with attachment"""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender
        msg['To'] = recipient
        msg['Date'] = formatdate(localtime=True)
        msg['Subject'] = subject
        
        # Add body
        msg.attach(MIMEText(body, 'plain'))
        
        # Add attachment
        try:
            with open(attachment_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
            
            encoders.encode_base64(part)
            filename = os.path.basename(attachment_path)
            part.add_header('Content-Disposition', f'attachment; filename= {filename}')
            msg.attach(part)
        except Exception as e:
            print(f"❌ Error attaching resume: {e}")
            return False
        
        # Send email
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender, password)
            server.send_message(msg)
        
        print(f"✅ Email sent to: {recipient}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to send to {recipient}: {str(e)}")
        return False

# ============= MAIN EXECUTION =============
def main():
    print("=" * 60)
    print("BULK EMAIL SENDER WITH RESUME")
    print("=" * 60)
    
    # Check files exist
    if not check_files():
        print("\n❌ Files not found! Please check your paths.")
        return
    
    # Extract emails
    print("\n📧 Extracting emails from CSV...")
    emails = extract_emails_from_csv(CSV_PATH)
    print(f"✅ Found {len(emails)} unique valid emails")
    
    if not emails:
        print("❌ No valid emails found!")
        return
    
    # Show preview
    print("\n📋 Email Preview:")
    print(f"From: {SENDER_EMAIL}")
    print(f"Subject: {SUBJECT}")
    print(f"Recipients: {len(emails)}")
    print(f"Attachment: Resume PDF")
    print(f"Delay between emails: 2 seconds")
    
    # Confirmation
    print("\n" + "-" * 60)
    user_input = input("⚠️  Continue sending emails? (yes/no): ").lower()
    if user_input != 'yes':
        print("❌ Cancelled!")
        return
    
    # Send emails
    print("\n" + "=" * 60)
    print("SENDING EMAILS...")
    print("=" * 60 + "\n")
    
    sent_count = 0
    failed_count = 0
    
    for idx, email in enumerate(emails, 1):
        print(f"[{idx}/{len(emails)}] Sending to {email}...")
        
        if send_email(SENDER_EMAIL, SENDER_PASSWORD, email, SUBJECT, BODY, RESUME_PATH):
            sent_count += 1
        else:
            failed_count += 1
        
        # Delay between emails to avoid rate limiting
        if idx < len(emails):
            time.sleep(2)
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"✅ Successfully sent: {sent_count}")
    print(f"❌ Failed: {failed_count}")
    print(f"📊 Total: {len(emails)}")
    print("=" * 60)
    
    if sent_count > 0:
        print("\n🎉 Bulk email campaign completed!")
    

if __name__ == "__main__":
    main()
