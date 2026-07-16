from backend.app.services.form_service import detect_form

print(detect_form("Mujhe Aadhaar update karwana hai"))
print(detect_form("Mujhe ration card banwana hai"))
print(detect_form("Main budhapa pension ke liye apply karna chahta hoon"))