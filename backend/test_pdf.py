from backend.app.services.pdf_fill_service import fill_pdf

data = {
    "name": "Radhika Sharma",
    "age": "22",
    "address": "Hisar, Haryana",
    "mobile": "9876543210",
    "aadhaar": "123456789012"
}

fill_pdf(
    "backend/forms/fillable_sample_form.pdf",
    "backend/forms/output.pdf",
    data
)

print("PDF Filled Successfully!")