import ollama
import json

MODEL_NAME = "llama3.2:3b"


def extract_fields(text: str):
    prompt = f"""
You are an AI that extracts information from user text.

Return ONLY valid JSON.

Extract these fields:
- name
- age
- address

If any field is missing, keep it as null.

User Text:
{text}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response["message"]["content"]

    try:
        return json.loads(content)
    except:
        return {
            "raw_response": content
        }