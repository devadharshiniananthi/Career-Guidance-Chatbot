from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    methods = getattr(model, "supported_actions", None)

    if methods:
        print(model.name)
        print("Supported Actions:", methods)
        print("-" * 50)