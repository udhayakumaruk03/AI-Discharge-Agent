from pdf_reader import extract_pdf_text

text = extract_pdf_text(
    "patients/patient2.pdf"
)

print(text)