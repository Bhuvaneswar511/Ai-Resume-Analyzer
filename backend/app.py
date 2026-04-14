import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from PyPDF2 import PdfReader
import docx
from openai import OpenAI

app = Flask(__name__)
CORS(app)

# 🔑 Load API key lazily (only when needed)
def get_openai_client():
    # Retrieve the key from your environment variable
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is not set!")
    
    # Explicitly initialize the client with just the API key
    # This avoids passing hidden arguments that cause the 'proxies' error
    return OpenAI(api_key=api_key)


# 📄 Extract text from PDF
def extract_pdf(file):
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        if not text.strip():
            raise ValueError("PDF appears to be empty or unreadable (possibly scanned image).")
        return text
    except Exception as e:
        raise ValueError(f"Failed to read PDF: {str(e)}")


# 📄 Extract text from DOCX
def extract_docx(file):
    try:
        doc = docx.Document(file)
        text = "\n".join([p.text for p in doc.paragraphs])
        if not text.strip():
            raise ValueError("DOCX file appears to be empty.")
        return text
    except Exception as e:
        raise ValueError(f"Failed to read DOCX: {str(e)}")


# 🧠 AI Analysis using updated OpenAI v1.x API
def analyze_resume(resume_text, job_desc):
    client = get_openai_client()
    prompt = f"""
You are an expert technical recruiter and career coach.

Analyze the resume against the job description below and provide a structured evaluation.

Resume:
{resume_text}

Job Description:
{job_desc}

Provide your analysis in this exact format:

**Match Score: [0-100]/100**

**Matched Skills:**
- List the skills and qualifications from the resume that match the job description

**Missing Skills:**
- List important skills/qualifications from the job description that are absent in the resume

**Suggestions to Improve:**
- Provide 3-5 specific, actionable suggestions to make this resume a stronger match

**Summary:**
Write 2-3 sentences summarizing the overall fit and the most important thing the candidate should do.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content


# 🚀 API Route
@app.route("/analyze", methods=["POST"])
def analyze():
    # Validate file upload
    if "resume" not in request.files:
        return jsonify({"error": "No resume file uploaded."}), 400

    file = request.files["resume"]

    if not file.filename:
        return jsonify({"error": "No file selected."}), 400

    # Validate job description
    job_desc = request.form.get("job_description", "").strip()
    if not job_desc:
        return jsonify({"error": "Job description is required."}), 400

    # Extract text based on file type (case-insensitive check)
    filename_lower = file.filename.lower()

    try:
        if filename_lower.endswith(".pdf"):
            resume_text = extract_pdf(file)
        elif filename_lower.endswith(".docx"):
            resume_text = extract_docx(file)
        else:
            return jsonify({"error": "Unsupported file type. Please upload a PDF or DOCX file."}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 422

    # Run AI analysis
    try:
        result = analyze_resume(resume_text, job_desc)
    except Exception as e:
        return jsonify({"error": f"AI analysis failed: {str(e)}"}), 500

    return jsonify({"analysis": result})


# Health check endpoint
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    print("🚀 Starting AI Resume Analyzer...")
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  WARNING: OPENAI_API_KEY environment variable is not set!")
        print("   The /health endpoint will work, but /analyze will fail.")
        print("   To set the API key, run:")
        print("   - Windows:  $env:OPENAI_API_KEY='your-key-here'")
        print("   - Linux/Mac: export OPENAI_API_KEY='your-key-here'")
    app.run(debug=True)