import os
import mimetypes
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()
EMAIL_ADDRESS = os.getenv("OUTLOOK_EMAIL")
EMAIL_PASSWORD = os.getenv("OUTLOOK_PASSWORD")

def send_email(subject, body, to_email, cc_email="", bcc_email="", attachment_path=""):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_email
    if cc_email:
        msg["Cc"] = cc_email

    recipients = [to_email] + cc_email.split(",") + bcc_email.split(",")
    msg.set_content(body)

    # Attach file if path is provided and valid
    if attachment_path and os.path.exists(attachment_path):
        mime_type, _ = mimetypes.guess_type(attachment_path)
        maintype, subtype = mime_type.split("/") if mime_type else ("application", "octet-stream")
        with open(attachment_path, "rb") as f:
            msg.add_attachment(f.read(),
                               maintype=maintype,
                               subtype=subtype,
                               filename=os.path.basename(attachment_path))

    try:
        with smtplib.SMTP("smtp.office365.com", 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg, to_addrs=recipients)
        print("✅ Email sent successfully.")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
