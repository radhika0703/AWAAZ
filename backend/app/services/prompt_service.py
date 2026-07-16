def build_extraction_prompt(text: str):
    return f"""
You are an expert information extraction AI.

Extract information ONLY from the user's text.

Return ONLY valid JSON.

JSON format:

{{
  "fields": {{
    "name": null,
    "age": null,
    "address": null
  }}
}}

VERY IMPORTANT RULES:

1. Extract "name" ONLY if the user explicitly says:
   - "Mera naam ..."
   - "Meri naam ..." (if spoken incorrectly)
   - "My name is ..."
   - "Name is ..."

2. NEVER treat words like:
   - Mera
   - Meri
   - Mere
   - Main
   as a person's name.

3. Extract age ONLY if the user mentions age.

4. Extract address ONLY if a location or address is mentioned.

5. If a field is not present, return null.

6. Do not guess or invent any value.

User Text:
{text}

Return ONLY JSON.
"""