QUESTION_MAP = {
    "name": "Kripya apna poora naam batayein.",
    "age": "Kripya apni age batayein.",
    "address": "Kripya apna poora address batayein.",
    "mobile": "Kripya apna mobile number batayein.",
    "family_members": "Parivaar me kitne sadasya hain?"
}


def get_next_question(missing_fields):

    if not missing_fields:
        return "Dhanyavaad. Saari jaankari prapt ho gayi."

    field = missing_fields[0]

    return QUESTION_MAP.get(field, f"Kripya {field} batayein.")