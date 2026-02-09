import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY not found in .env")
    exit(1)

print("Testing Groq API and listing available models...")

try:
    client = Groq(api_key=api_key)
    models = client.models.list()
    print("\nAvailable Groq Models:")
    print("-" * 60)
    for model in models.data:
        print(f"ID: {model.id}")
        print(f"  Created: {model.created}")
        if hasattr(model, 'owned_by'):
            print(f"  Owner: {model.owned_by}")
        print()
except Exception as e:
    print(f"Error: {e}")
