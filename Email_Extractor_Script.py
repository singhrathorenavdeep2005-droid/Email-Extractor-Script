import re

def extract_emails(input_file, output_file):
    try:
        with open(input_file, 'r') as file:
            text = file.read()
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)

        if emails:
            with open(output_file, 'w') as out:
                for email in emails:
                    out.write(email + "\n")
            print(f"✅ Found and saved {len(emails)} email(s) to {output_file}")
        else:
            print("⚠ No emails found in the file.")
    except FileNotFoundError:
        print("❌ Input file not found! Make sure the file exists.")

# Example Usage
if __name__ == "__main__":
    extract_emails("sample.txt", "emails_extracted.txt")
