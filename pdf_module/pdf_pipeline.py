from PyPDF2 import PdfReader
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

def process_pdf(input_pdf_path, output_pdf_path, ai_engine):
    # 1. Read PDF text
    reader = PdfReader(input_pdf_path)
    extracted_text = ""

    for page in reader.pages:
        extracted_text += page.extract_text() + "\n"

    if len(extracted_text.strip()) < 50:
        raise ValueError("PDF content too small")

    # 2. Generate Q&A using your trained model
    questions = [
        "Explain the document briefly",
        "What are the key concepts discussed?",
        "Summarize this content in simple words"
    ]

    qa_pairs = []
    for q in questions:
        prompt = f"Context:\n{extracted_text}\n\nQuestion: {q}"
        answer = ai_engine.get_response(prompt)
        qa_pairs.append((q, answer))

    # 3. Create QA PDF
    styles = getSampleStyleSheet()
    pdf = SimpleDocTemplate(output_pdf_path)
    content = []

    for i, (q, a) in enumerate(qa_pairs, 1):
        content.append(Paragraph(f"<b>Q{i}. {q}</b>", styles["Normal"]))
        content.append(Paragraph(f"Ans: {a}", styles["Normal"]))
        content.append(Paragraph("<br/>", styles["Normal"]))

    pdf.build(content)
