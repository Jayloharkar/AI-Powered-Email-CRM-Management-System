from .agents.email_generator import generate_email
from .agents.email_sender import send_email
from .agents.crm_logger import log_crm_entry
from .agents.crm_retriever import retrieve_crm_entry
import os

def email_workflow():
    print("\n🤖 Email Assistant: Let's compose an email!")
    print("1. ✨ Generate email with AI")
    print("2. ✍️ Write your own manually")
    mode = input("Choose (1/2): ").strip()

    subject = input("📌 Subject: ")
    to_email = input("📨 To: ")
    name = input("👤 Recipient Name: ")

    if mode == "1":
        body = generate_email(subject)
        print("\n🧠 AI-Generated Email:")
    else:
        print("\n✍️ Write your email body:")
        body = input()

    cc_email = input("Optional CC (or press Enter): ").strip()
    bcc_email = input("Optional BCC (or press Enter): ").strip()
    attachment_path = ""

    if input("📎 Do you want to upload a file as attachment? (y/n): ").strip().lower() == "y":
        filename = input("📁 Enter filename or drag-and-drop path here: ").strip()
        if os.path.exists(filename):
            attachment_path = filename
            print(f"✅ File '{os.path.basename(filename)}' attached.")
        else:
            print("⚠️ File not found! Skipping attachment.")

    while True:
        print("\n📬 Email Preview")
        print(f"To: {to_email}")
        print(f"CC: {cc_email if cc_email else 'None'}")
        print(f"BCC: {bcc_email if bcc_email else 'None'}")
        print(f"Subject: {subject}")
        print(f"Attachment: {os.path.basename(attachment_path) if attachment_path else 'None'}")
        print(f"Body:\n{body}")

        action = input("\nWhat would you like to do? (s)end / (e)dit / (c)ancel: ").strip().lower()
        if action == "s":
            send_email(subject, body, to_email, cc_email, bcc_email, attachment_path)
            print("✅ Email sent.")
            break
        elif action == "e":
            print("\nWhat would you like to edit?")
            print("1. Subject")
            print("2. Body")
            print("3. Both")
            print("4. CC/BCC/Attachment")
            choice = input("Choose (1/2/3/4): ").strip()
            if choice == "1":
                subject = input("Enter new subject: ")
            elif choice == "2":
                body = input("Enter new body: ")
            elif choice == "3":
                subject = input("Enter new subject: ")
                body = input("Enter new body: ")
            elif choice == "4":
                cc_email = input("Enter new CC (or leave blank): ")
                bcc_email = input("Enter new BCC (or leave blank): ")
                if input("Upload a different file? (y/n): ").strip().lower() == "y":
                    filename = input("Enter new filename: ").strip()
                    if os.path.exists(filename):
                        attachment_path = filename
                        print(f"✅ File '{os.path.basename(filename)}' attached.")
                    else:
                        print("⚠️ File not found. Skipping attachment.")
        elif action == "c":
            print("❌ Email cancelled.")
            break
        else:
            print("⚠️ Invalid choice.")

def crm_workflow():
    print("\n🗂️ CRM Assistant")
    print("1. ➕ Add CRM Entry")
    print("2. 🔍 Retrieve CRM Entry by Name")
    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        subject = input("Subject/Note: ")
        company = input("Company: ")
        log_crm_entry(name, email, subject, company)
    elif choice == "2":
        name = input("Enter name to search: ")
        retrieve_crm_entry(name)
    else:
        print("❌ Invalid CRM option.")

def main():
    print("\n👋 Welcome to the Multi-Agent Assistant!")
    while True:
        print("\nMain Menu:")
        print("1. 📧 Email Assistant")
        print("2. 🗂️ CRM Assistant")
        print("3. 🚪 Exit")
        choice = input("Choose (1/2/3): ").strip()

        if choice == "1":
            email_workflow()
        elif choice == "2":
            crm_workflow()
        elif choice == "3":
            print("👋 Goodbye! See you next time.")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
