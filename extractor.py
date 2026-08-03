"""Extract structured data from tech pack text using Claude."""
import os, json, anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

PROMPT = """You are a tech pack extraction agent. Return ONLY valid JSON with these fields:
- "style_name": string
- "buyer": string
- "fabric_bom": array of strings
- "construction_operations": array of strings
- "missing_or_ambiguous": array of strings 

TECH PACK TEXT:
"""

def extract_fields(text):
    """Send text to Claude and return parsed JSON."""
    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=1500,
        messages=[
            {"role": "user", "content": PROMPT + text}
        ],
    )
    raw = message.content[0].text.strip()

    # Remove markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    return json.loads(raw)

if __name__ == "__main__":
    from readers import read_document

    text = read_document("data/techpack_03.pdf")
    result = extract_fields(text)
    print(json.dumps(result, indent=2))