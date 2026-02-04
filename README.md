# Email Checker Automation

Automated tool to extract email addresses from files in the `Emails` folder and identify which emails have not been sent yet by comparing against `sent_emails.txt`.

## Features

- 📧 Extracts email addresses from multiple file formats (.docx, .txt, .csv, .log)
- 🔍 Compares extracted emails against a sent emails list
- 📝 Automatically creates/updates `notsentemail.txt` with unsent emails
- 🚫 Prevents duplicate entries
- 🔄 Case-insensitive email matching

## Requirements

- Python 3.6 or higher
- `python-docx` library (for reading .docx files)

## Installation

1. Install the required dependency:
```bash
pip install -r SentEmailCheckerAutomation/requirements.txt
```

Or install directly:
```bash
pip install python-docx
```

## Project Structure

```
CheckSentEmailAutomation/
├── Emails/                    # Folder containing source files with emails
│   └── emails - Copy.docx
├── sent_emails.txt            # List of emails that have already been sent
├── notsentemail.txt           # Output file with emails that haven't been sent
├── SentEmailCheckerAutomation/
│   ├── sentemails.py          # Main script
│   └── requirements.txt       # Python dependencies
└── README.md                  # This file
```

## Usage

1. Place your email source files in the `Emails` folder (supports .docx, .txt, .csv, .log, and other text formats)

2. Ensure `sent_emails.txt` exists in the root directory with one email per line:
```
example1@email.com
example2@email.com
```

3. Run the script:
```bash
python SentEmailCheckerAutomation/sentemails.py
```

Or from the `SentEmailCheckerAutomation` directory:
```bash
cd SentEmailCheckerAutomation
python sentemails.py
```

4. The script will:
   - Extract all email addresses from files in the `Emails` folder
   - Compare them against `sent_emails.txt`
   - Append any emails not found in `sent_emails.txt` to `notsentemail.txt`

## How It Works

1. **Email Extraction**: Scans all files in the `Emails` folder and extracts email addresses using regex pattern matching
2. **Comparison**: Loads emails from `sent_emails.txt` and compares them (case-insensitive) with extracted emails
3. **Output**: Writes emails that are not in the sent list to `notsentemail.txt`, avoiding duplicates

## Supported File Formats

- `.docx` - Microsoft Word documents
- `.txt` - Plain text files
- `.csv` - Comma-separated values
- `.log` - Log files
- Other text-based formats (attempts to read as plain text)

## Notes

- Email matching is case-insensitive
- Duplicate emails in source files are automatically deduplicated
- The script appends to `notsentemail.txt` without overwriting existing entries
- If `sent_emails.txt` doesn't exist, all extracted emails will be added to `notsentemail.txt`

## Example Output

```
============================================================
Email Checker - Finding Unsent Emails
============================================================

1. Extracting emails from 'Emails' folder...
Processing: emails - Copy.docx
  Found 150 emails in emails - Copy.docx
   Total unique emails found: 150

2. Loading sent emails from 'sent_emails.txt'...
   Total sent emails loaded: 1806

3. Checking which emails are not in 'sent_emails.txt'...
   Found 25 emails not in sent list

4. Writing to 'notsentemail.txt'...
Added 25 new emails to notsentemail.txt

============================================================
Process completed!
============================================================
```

