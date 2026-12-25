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

def build_context(position):
    orders = []
    for i in range(1000, 3000):
        orders.append(f"Order {i}: status delivered, carrier UPS, total $42.10")
    planted = "Order 7777: status delayed, refund code ZX-9917"
    # planted at begining, middle and end
    if position == "start":
        orders.insert(0, planted)
    elif position == "end":
        orders.append(planted)
    else:
        orders.insert(len(orders)//2, planted)
    return "\n".join(orders)

client = genai.Client(api_key=api_key)

for position in ["start", "middle", "end"]: 
    for run in range(1):
        context = build_context(position)
        prompt = context + "\n\n What is the refund code for order 7777? Answer with the code only."
        start = time.time()

        response = client.models.generate_content(
            model = MODEL,
            contents = prompt
        )
        elapsed = time.time() - start
        correct = "ZX-9917"
        print(position, run,response.text.strip(), repr(response.text.strip()), response.usage_metadata.prompt_token_count, response.usage_metadata.candidates_token_count, round(elapsed, 2))
        time.sleep(10)

