import pandas as pd

def retrieve_crm_entry(name: str):
    file_path = "CRM_Entry.xlsx"
    try:
        df = pd.read_excel(file_path, engine="openpyxl")
        result = df[df["Name"].str.lower() == name.lower()]
        if not result.empty:
            print("\n🔎 CRM Entries Found:")
            print(result.to_string(index=False))
        else:
            print(f"🔍 No CRM entry found for name: {name}")
    except FileNotFoundError:
        print("❌ CRM file not found.")
    except KeyError:
        print("❌ 'Name' column not found in CRM_Entry.xlsx")
