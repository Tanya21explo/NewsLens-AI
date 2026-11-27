
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
import fitz
import os
import re

# =====================================
# 1. CONFIGURATION
# =====================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Use only this Gemini model
MODEL_NAME = "models/gemini-3.1-flash-lite"

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

newsletter_text = ""


# =====================================
# 2. HOME PAGE
# =====================================

@app.route("/")
def home():
    return render_template("index.html")


# =====================================
# 3. PDF UPLOAD
# =====================================

@app.route("/upload", methods=["POST"])
def upload():

    global newsletter_text

    if "pdf" not in request.files:
        return jsonify({"error": "No PDF file selected"}), 400

    file = request.files["pdf"]

    if file.filename == "":
        return jsonify({"error": "Please select a PDF file"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Please upload a PDF file"}), 400

    try:
        pdf_data = file.read()

        document = fitz.open(stream=pdf_data, filetype="pdf")

        extracted_text = []

        for page in document:
            page_text = page.get_text()

            page_text = re.sub(
                r"\s+",
                " ",
                page_text
            ).strip()

            if page_text:
                extracted_text.append(page_text)

        document.close()

        newsletter_text = "\n\n".join(extracted_text)

        if not newsletter_text.strip():
            return jsonify({
                "error": "No readable text found in this PDF."
            }), 400

        return jsonify({
            "message": "PDF uploaded successfully!",
            "pages": len(extracted_text),
            "filename": file.filename
        })

    except Exception as e:

        print("UPLOAD ERROR:", e)

        return jsonify({
            "error": "Error reading PDF: " + str(e)
        }), 500


# =====================================
# 4. RETRIEVE EVIDENCE
# =====================================

def retrieve_evidence(question, text):

    chunk_size = 1200
    overlap = 250

    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(text), step):

        chunk = text[i:i + chunk_size].strip()

        if chunk:
            chunks.append(chunk)

    stop_words = {
        "what", "when", "where", "who", "why", "how",
        "is", "are", "was", "were", "the", "a", "an",
        "in", "on", "at", "of", "to", "for", "and",
        "do", "does", "did", "can", "could", "tell",
        "me", "about", "please", "explain", "this",
        "that", "it", "from", "with", "which", "give",
        "describe", "according", "newsletter", "find",
        "information", "details", "discussed"
    }

    question_words = set(
        re.findall(r"\b[a-zA-Z0-9]+\b", question.lower())
    )

    question_words -= stop_words

    scored_chunks = []

    for chunk in chunks:

        chunk_words = set(
            re.findall(r"\b[a-zA-Z0-9]+\b", chunk.lower())
        )

        score = len(question_words & chunk_words)

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    if scored_chunks:

        selected = []

        for score, chunk in scored_chunks[:4]:

            if chunk not in selected:
                selected.append(chunk)

        return "\n\n".join(selected)

    return "\n\n".join(chunks[:3])


# =====================================
# 5. ASK QUESTION / RETRIEVE EVIDENCE
# =====================================

@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()

    question = data.get("question", "").strip()

    if not newsletter_text:
        return jsonify({
            "error": "Please upload a PDF first."
        }), 400

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    evidence = retrieve_evidence(
        question,
        newsletter_text
    )

    return jsonify({
        "evidence": evidence
    })


# =====================================
# 6. AI GENERATED ANSWER
# =====================================

@app.route("/generate-answer", methods=["POST"])
def generate_answer():

    data = request.get_json()

    question = data.get("question", "").strip()
    evidence = data.get("evidence", "").strip()

    if not question or not evidence:

        return jsonify({
            "answer": "Question or evidence is missing."
        }), 400

    prompt = f"""
You are NewsLens AI, a newsletter question-answering assistant.

Answer the user's question using ONLY the retrieved evidence.

Instructions:
- Use simple and clear English.
- Give a direct answer.
- Do not invent information.
- Do not use outside knowledge.
- Do not mention page numbers.
- If the answer is not available in the evidence,
  clearly say that the provided text does not contain the answer.

Question:
{question}

Retrieved Evidence:
{evidence}

Answer:
"""

    try:

        print("Generating answer using:", MODEL_NAME)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        answer = response.text

        print("AI ANSWER GENERATED SUCCESSFULLY")

        return jsonify({
            "answer": answer
        })

    except Exception as e:

        print("GEMINI ERROR:", e)

        return jsonify({
            "answer": "AI answer generation failed. Please try again later."
        }), 500


# =====================================
# 7. FILE SIZE ERROR
# =====================================

@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "error": "PDF is too large. Please upload a smaller file."
    }), 413


# =====================================
# 8. RUN APPLICATION
# =====================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
