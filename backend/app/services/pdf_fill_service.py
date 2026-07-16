from fillpdf import fillpdfs


INPUT_PDF = "backend/forms/fillable_sample_form.pdf"
OUTPUT_PDF = "backend/forms/output.pdf"


def fill_pdf(fields):

    data = {
        "name": fields.get("name", ""),
        "age": str(fields.get("age", "")),
        "address": fields.get("address", ""),
        "mobile": fields.get("mobile", ""),
        "aadhaar": fields.get("aadhaar", "")
    }

    fillpdfs.write_fillable_pdf(
        INPUT_PDF,
        OUTPUT_PDF,
        data
    )

    return OUTPUT_PDF