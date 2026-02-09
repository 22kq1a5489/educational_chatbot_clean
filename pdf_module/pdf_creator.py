from fpdf import FPDF

def create_qa_pdf(qa_pairs, output_path="generated_qa.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", size=12)

    for q, a in qa_pairs:
        pdf.multi_cell(0, 10, f"Q: {q}")
        pdf.ln(2)
        pdf.multi_cell(0, 10, f"A: {a}")
        pdf.ln(5)

    pdf.output(output_path)