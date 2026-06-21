import google.generativeai as genai
import os, json, re

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash-lite")
def get_saving_suggestions(expenses_summary, budget_summary):
    prompt = f"""
You are a personal finance advisor for a student in India.
Analyse the following monthly expense data and give 3-5 specific saving tips.
Keep suggestions practical. Use rupee symbol.
Return ONLY a JSON array like: ["tip1", "tip2", "tip3"]

Monthly expenses: {expenses_summary}
Monthly budget: {budget_summary}
"""
    response = model.generate_content(prompt)
    raw = re.sub(r'```json|```', '', response.text).strip()
    return json.loads(raw)