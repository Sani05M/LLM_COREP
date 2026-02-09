
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY not found in .env")
    exit(1)

print(f"GROQ_API_KEY found: {api_key[:5]}...")

try:
    client = Groq(api_key=api_key)
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": "Explain the importance of fast language models",
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    print("Groq Connection Successful!")
    print(chat_completion.choices[0].message.content[:100] + "...")
except Exception as e:
    print(f"Groq Connection Failed: {e}")
