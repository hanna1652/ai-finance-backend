import google.generativeai as genai
import os, json, re, time
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash-lite")

def generate_quiz_from_text(text, num_questions=5):
    time.sleep(2)
    prompt = f"""
You are a quiz generator. Based on the following study notes or topic, generate {num_questions} multiple choice questions.
Return ONLY valid JSON in this exact format with no extra text:
{{
  "questions": [
    {{
      "question": "...",
      "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
      "answer": "A"
    }}
  ]
}}

Study Notes or Topic:
{text[:3000]}
"""
    response = model.generate_content(prompt)
    raw = response.text.strip()
    raw = re.sub(r'```json|```', '', raw).strip()
    return json.loads(raw)