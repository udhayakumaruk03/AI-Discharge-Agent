from pdf_reader import extract_pdf_text
from summarizer import generate_summary
from validator import validate_summary
from conflict_checker import detect_conflicts

def run_agent(pdf_path):

    # Step 1: Extract text
    text = extract_pdf_text(pdf_path)

    # Step 2: Generate summary
    summary = generate_summary(text)

    # Step 3: Validate summary
    validations = validate_summary(summary)

    # Step 4: Detect conflicts
    conflicts = detect_conflicts(text)

    return {
        "summary": summary,
        "validations": validations,
        "conflicts": conflicts
    }