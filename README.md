# Multi-Agent Email & CRM Assistant

A command-line assistant for composing and sending emails (with AI-powered generation and attachments) and managing a simple CRM using Excel. Built with Python, OpenAI/Cerebras, and Outlook SMTP.

## Features

- **Email Assistant**
  - Compose emails manually or generate with AI (Cerebras LLM).
  - Add CC, BCC, and file attachments.
  - Send emails via Outlook SMTP.

- **CRM Assistant**
  - Log new CRM entries (Name, Email, Subject/Note, Company) to an Excel file.
  - Retrieve CRM entries by name.

## Project Structure

```
main.py
requirements.txt
.env
CRM_Entry.xlsx
agents/
    __init__.py
    crm_logger.py
    crm_retriever.py
    email_generator.py
    email_sender.py
```

## Setup

1. **Clone the repository**

2. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Create a `.env` file in the root directory (already present in this project):

   ```
   OUTLOOK_EMAIL=your_outlook_email@example.com
   OUTLOOK_PASSWORD=your_outlook_password
   CEREBRAS_API_KEY=your_cerebras_api_key
   ```

4. **(Optional) Prepare CRM Excel file**

   The CRM will auto-create `CRM_Entry.xlsx` if it doesn't exist.

## Usage

Run the assistant:

```sh
python main.py
```

Follow the on-screen prompts to use the Email or CRM Assistant.

## Requirements

- Python 3.8+
- Outlook account for SMTP
- Cerebras API key for AI email generation

## Agents

- [`agents.email_generator`](agents/email_generator.py): Generates email body using Cerebras LLM.
- [`agents.email_sender`](agents/email_sender.py): Sends emails via Outlook SMTP.
- [`agents.crm_logger`](agents/crm_logger.py): Logs CRM entries to Excel.
- [`agents.crm_retriever`](agents/crm_retriever.py): Retrieves CRM entries by name.

## License

MIT License

---

**Note:** Do not commit sensitive information (like real passwords or API keys) to version control.