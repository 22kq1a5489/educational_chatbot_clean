from flask import Flask, request, jsonify, render_template, send_file
import os

# Replace with your AI engine
from ai_engine import AIEngine
from pdf_module.pdf_pipeline import process_pdf

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PDF = os.path.join(BASE_DIR, "generated_qa.pdf")

ai = AIEngine()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    reply = ai.get_response(data.get("message", ""))
    return jsonify({"response": reply})


@app.route("/upload_pdf", methods=["POST"])
def upload_pdf():
    if "pdf" not in request.files:
        return jsonify({"error": "No file"}), 400

    pdf = request.files["pdf"]
    upload_path = os.path.join(BASE_DIR, "uploaded.pdf")
    pdf.save(upload_path)

    # Process PDF and generate output PDF
    process_pdf(upload_path, OUTPUT_PDF, ai)

    return jsonify({
        "message": "Q&A PDF generated successfully!",
        "download_url": "/download_pdf"
    })


@app.route("/download_pdf")
def download_pdf():
    if os.path.exists(OUTPUT_PDF):
        return send_file(
            OUTPUT_PDF,
            as_attachment=True,
            download_name="generated_qa.pdf"
        )
    else:
        return jsonify({"error": "File not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000)
