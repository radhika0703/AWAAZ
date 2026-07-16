from backend.app.config.forms import FORMS


def validate_fields(data: dict):

    form_type = data.get("form_type", "general")

    fields = data.get("fields", {})

    missing = []

    if form_type in FORMS:

        required_fields = FORMS[form_type]["required_fields"]

    else:

        required_fields = fields.keys()

    for field in required_fields:

        value = fields.get(field)

        if value is None or value == "":
            missing.append(field)

    data["missing_fields"] = missing

    return data