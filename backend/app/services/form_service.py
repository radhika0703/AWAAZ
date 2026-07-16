from backend.app.config.forms import FORMS


def detect_form(text: str):

    text = text.lower()

    for form_name, form in FORMS.items():

        for keyword in form["keywords"]:

            if keyword.lower() in text:
                return form_name

    return "general"