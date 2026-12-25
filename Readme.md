# Agentic AI Lab

Hands-on experiments testing real LLM behavior with Python + Gemini API

## Setup 
1. `python3 -m venv .venv && source .venv/bin/activate`
2. `pip3 install -r requirements.txt`
3. copy `.env.example` to `.env`, add your Gemini API key
4. run experiment below


## Experiments

### 1. first_call.py - first real model call
Minimal Gemini call measuring input/output tokens and latency
Result: input 11 tokens, output 27 tokens, latency 1.64s (gemini-3.1-flash-lite)

### 2. lost_in_middle.py - lost in the middle/ context position
Plants one fact (order 7777 refund code) at start/middle/end of thousands of filer order records;
measures retrieval accuracy, tokens, latency per position

Results (gemini-3.1-flash-lite):
|Filler | Input Tokens | Accuracy      | Latency start/middle/end          |
|-------|--------------|---------------|-----------------------------------|
| 200   |    4,239     |   9/9         | 0.41 - 0.76s all positions        |
| 2,000 |   42,039     |   3/3         | 1.11s / 2.2 s / 1.34 s            |
| 3,000 |   63,039     | 7/7 completed | 0.80-0.87s / 1.77 - 4.12s / 1.36s |

Findings:
1. Unique-needle retrieval held at 63k input tokens, all positions
2. Middle-position latency consistently highest
3. input tokens domainate cost: ~42K in vs 6 out per run
4. Free-tier TPM limit (250K/min) hit at 315K - token budgeting matters
5. Production context failures come from ambiguous/conflicting/similar content, not unique-needle search. 
   Fix: retrieve fewer, better chunks (top-k + ranked), summarize, send only needed fields


## Notes
- API key lives in `.env` (gitignored), never in code
- Fake order data only

