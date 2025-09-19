import pandas as pd
from datetime import datetime

def log_crm_entry(name: str, email: str, subject: str, company_name: str):
    entry = {
        "Name": name,
        "Email": email,
        "Subject": subject,
        "Company Name": company_name,
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    }

    file_path ="CRM_Entry.xlsx"  # Fixed path with raw string

    try:
        df = pd.read_excel(file_path, engine="openpyxl")
        df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    except FileNotFoundError:
        df = pd.DataFrame([entry])

    df.to_excel(file_path, index=False, engine="openpyxl")
    print("CRM entry logged successfully.")
