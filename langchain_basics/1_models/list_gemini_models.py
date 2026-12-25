"""Print the Gemini models your key can use."""

import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise SystemExit("Add GOOGLE_API_KEY to your .env file first")

for model in genai.Client(api_key=os.environ["GOOGLE_API_KEY"]).models.list():
    if "generateContent" in (model.supported_actions or []):
        print(model.name)
