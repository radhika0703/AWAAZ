import ollama
import json

from backend.app.services.memory_service import (
    save_fields,
    get_memory,
    merge_memory
)

from backend.app.services.validation_service import validate_fields
from backend.app.services.prompt_service import build_extraction_prompt
from backend.app.services.form_service import detect_form
from backend.app.services.conversation_service import get_next_question

MODEL_NAME = "llama3.2:3b"




def extract_fields(text: str):
    form_type = detect_form(text)

    prompt = build_extraction_prompt(text)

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

    print("\n===== Llama Raw Response =====")
    print(content)
    print("==============================\n")

    try:
        result = json.loads(content)

        result["form_type"] = form_type

        result = validate_fields(result)
        save_fields(result["fields"])

        result["fields"] = merge_memory(result["fields"])

        result["memory"] = get_memory()

        result["next_question"] = get_next_question(result["missing_fields"])

        return result

    except:
        return {
         "raw_response": content
    }