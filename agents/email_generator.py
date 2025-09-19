import os
from dotenv import load_dotenv
from cerebras.cloud.sdk import Cerebras

load_dotenv()

def generate_email(subject: str) -> str:
    try:
        client = Cerebras(
            api_key=os.environ.get("CEREBRAS_API_KEY")
        )
        prompt = (
            f"Write a professional email body for the subject: '{subject}'. "
            "Include a greeting, message, and closing."
        )
        stream = client.chat.completions.create(
            messages=[
                {"role": "system", "content": ""},
                {"role": "user", "content": prompt}
            ],
            model="llama-4-scout-17b-16e-instruct",
            stream=True,
            max_completion_tokens=2048,
            temperature=0.2,
            top_p=1
        )
        email_body = ""
        for chunk in stream:
            email_body += chunk.choices[0].delta.content or ""
        return email_body
    except Exception as e:
        print(f"❌ Failed to generate email: {e}")
        return "Sorry, I couldn't generate the email body."