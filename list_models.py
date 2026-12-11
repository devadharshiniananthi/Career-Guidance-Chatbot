from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    print("Name:", model.name)
    print("Supported Actions:", getattr(model, "supported_actions", "Not available"))
    print("-" * 50)