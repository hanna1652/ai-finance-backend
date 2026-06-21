import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash-lite")

def get_ai_response(user_message, history=[]):
    try:
        response = model.generate_content(
            f"You are a helpful academic assistant for students. "
            f"Answer clearly and concisely. User asks: {user_message}"
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"