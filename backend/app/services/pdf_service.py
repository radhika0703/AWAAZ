from pypdf import PdfReader


def read_pdf_fields(pdf_path):

    reader = PdfReader(pdf_path)

    fields = reader.get_fields()

    if fields is None:
        return {}

    return fields