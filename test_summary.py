from pdf_reader import extract_pdf_text
from summarizer import generate_summary

text = extract_pdf_text(
    "patients/patient2.pdf"
)

summary = generate_summary(text)

print(summary)