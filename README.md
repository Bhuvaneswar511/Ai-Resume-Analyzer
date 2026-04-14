# 🤖 AI Resume Analyzer

An AI-powered tool that compares a resume against a job description and returns a match score, missing skills, and actionable improvement suggestions — powered by GPT-4o-mini.

---

## ✨ Features

- Upload resume in **PDF or DOCX** format
- Paste any job description
- Get instant AI analysis:
  - **Match Score** (0–100)
  - **Matched Skills** found in both resume and JD
  - **Missing Skills** the resume lacks
  - **Actionable Suggestions** to improve the resume
  - **Summary** of overall fit

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| AI | OpenAI GPT-4o-mini |
| PDF Parsing | PyPDF2 |
| DOCX Parsing | python-docx |
| Frontend | HTML, CSS, Vanilla JS |

---

## 🚀 Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your OpenAI API key

> ⚠️ **Never hardcode your API key in source code.** Use an environment variable.

**On macOS/Linux:**
```bash
export OPENAI_API_KEY="sk-your-key-here"
```

**On Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=sk-your-key-here
```

**On Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

> Get your API key from: https://platform.openai.com/api-keys

### 4. Run the backend server

```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### 5. Open the frontend

Open `index.html` directly in your browser — **no extra server needed**.

---

## 📁 Project Structure

```
ai-resume-analyzer/
├── app.py              # Flask backend — API & AI logic
├── index.html          # Frontend UI
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 🔌 API Reference

### `POST /analyze`

Analyzes a resume against a job description.

**Request (multipart/form-data):**

| Field | Type | Description |
|-------|------|-------------|
| `resume` | File | PDF or DOCX resume file |
| `job_description` | String | Job description text |

**Response (JSON):**

```json
{
  "analysis": "**Match Score: 72/100**\n\n**Matched Skills:**\n- Python\n..."
}
```

**Error Response:**
```json
{
  "error": "Unsupported file type. Please upload a PDF or DOCX file."
}
```

### `GET /health`

Returns `{"status": "ok"}` — use to verify the server is running.

---

## ⚠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| `OPENAI_API_KEY not set` warning | Run the `export` command in step 3 before starting the server |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| `PDF appears unreadable` | Scanned image PDFs are not supported — use a text-based PDF or DOCX |
| `Connection refused` on frontend | Make sure `python app.py` is running first |

---

## 📄 License

MIT