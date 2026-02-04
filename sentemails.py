import os
import re
from pathlib import Path
import docx

def extract_emails_from_text(text):
    """Extract email addresses from text using regex."""
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    return emails

def read_text_file(file_path):
    """Read text from a text file."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return ""

def read_docx_file(file_path):
    """Read text from a .docx file."""
    try:
        doc = docx.Document(file_path)
        text = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
        return text
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return ""

def get_all_emails_from_folder(emails_folder):
    """Extract all email addresses from all files in the emails folder."""
    all_emails = set()
    emails_path = Path(emails_folder)
    
    if not emails_path.exists():
        print(f"Emails folder '{emails_folder}' not found!")
        return all_emails
    
    for file_path in emails_path.iterdir():
        if file_path.is_file():
            print(f"Processing: {file_path.name}")
            text = ""
            
            if file_path.suffix.lower() == '.docx':
                text = read_docx_file(file_path)
            elif file_path.suffix.lower() in ['.txt', '.csv', '.log']:
                text = read_text_file(file_path)
            else:
                # Try reading as text file for other formats
                text = read_text_file(file_path)
            
            emails = extract_emails_from_text(text)
            all_emails.update(emails)
            print(f"  Found {len(emails)} emails in {file_path.name}")
    
    return all_emails

def load_sent_emails(sent_emails_file):
    """Load all emails from sent_emails.txt into a set."""
    sent_emails = set()
    if os.path.exists(sent_emails_file):
        try:
            with open(sent_emails_file, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    email = line.strip().lower()
                    if email:
                        sent_emails.add(email)
        except Exception as e:
            print(f"Error reading {sent_emails_file}: {e}")
    else:
        print(f"Warning: {sent_emails_file} not found. All emails will be considered as not sent.")
    return sent_emails

def write_not_sent_emails(not_sent_emails, output_file):
    """Write not sent emails to notsentemail.txt."""
    try:
        existing_emails = set()
        if os.path.exists(output_file):
            with open(output_file, 'r', encoding='utf-8', errors='ignore') as f:
                existing_emails = {line.strip().lower() for line in f if line.strip()}
        
        # Only add new emails that aren't already in the file
        new_emails = not_sent_emails - existing_emails
        
        if new_emails:
            with open(output_file, 'a', encoding='utf-8') as f:
                for email in sorted(new_emails):
                    f.write(f"{email}\n")
            print(f"\nAdded {len(new_emails)} new emails to {output_file}")
        else:
            print(f"\nNo new emails to add. All emails are already in {output_file}")
    except Exception as e:
        print(f"Error writing to {output_file}: {e}")

def main():
    emails_folder = "Emails"
    sent_emails_file = "sent_emails.txt"
    not_sent_emails_file = "notsentemail.txt"
    
    print("=" * 60)
    print("Email Checker - Finding Unsent Emails")
    print("=" * 60)
    
    # Extract all emails from files in Emails folder
    print(f"\n1. Extracting emails from '{emails_folder}' folder...")
    all_emails = get_all_emails_from_folder(emails_folder)
    print(f"   Total unique emails found: {len(all_emails)}")
    
    # Load sent emails
    print(f"\n2. Loading sent emails from '{sent_emails_file}'...")
    sent_emails = load_sent_emails(sent_emails_file)
    print(f"   Total sent emails loaded: {len(sent_emails)}")
    
    # Find emails that are not in sent_emails.txt
    print(f"\n3. Checking which emails are not in '{sent_emails_file}'...")
    not_sent_emails = set()
    for email in all_emails:
        if email.lower() not in sent_emails:
            not_sent_emails.add(email.lower())
    
    print(f"   Found {len(not_sent_emails)} emails not in sent list")
    
    # Write to notsentemail.txt
    print(f"\n4. Writing to '{not_sent_emails_file}'...")
    write_not_sent_emails(not_sent_emails, not_sent_emails_file)
    
    print("\n" + "=" * 60)
    print("Process completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()

