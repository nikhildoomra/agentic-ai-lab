import os
import time

from dotenv import load_dotenv
from google import genai

API_KEY_NAME = "GEMINI_API_KEY"
MODEL = "gemini-3.1-flash-lite"

load_dotenv()
api_key = os.getenv(API_KEY_NAME)
if not api_key:
    raise RuntimeError(f"{API_KEY_NAME} is missing")

client = genai.Client(api_key=api_key)
prompt = "In one sentence: what is an AI agent?"
start = time.time()

response = client.models.generate_content(
    model = MODEL,
    contents = prompt
)
elapsed = time.time() - start

print(response.text)
print(f"input tokens: {response.usage_metadata.prompt_token_count}")
print(f"output tokens: {response.usage_metadata.candidates_token_count}")
print(f"latency sec: {round(elapsed, 2)}")


