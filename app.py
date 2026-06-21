from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app, origins="*")

@app.route('/')
def home():
    return jsonify({"message": "Backend is running!"})

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    if request.method == 'OPTIONS':
        return '', 200
    try:
        from modules.chat import get_ai_response
        data = request.json
        message = data.get('message', '')
        history = data.get('history', [])
        reply = get_ai_response(message, history)
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"}), 500

@app.route('/generate-quiz', methods=['POST', 'OPTIONS'])
def generate_quiz():
    if request.method == 'OPTIONS':
        return '', 200
    try:
        from modules.quiz import generate_quiz_from_text
        data = request.json
        text = data.get('text', '')
        count = data.get('count', 5)
        quiz = generate_quiz_from_text(text, count)
        return jsonify(quiz)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/saving-tips', methods=['POST', 'OPTIONS'])
def saving_tips():
    if request.method == 'OPTIONS':
        return '', 200
    try:
        from modules.finance import get_saving_suggestions
        data = request.json
        expenses = data.get('expensesSummary', '')
        budget = data.get('budgetSummary', '')
        tips = get_saving_suggestions(expenses, budget)
        return jsonify({"tips": tips})
    except Exception as e:
        return jsonify({"tips": [f"Error: {str(e)}"]}), 500

if __name__ == '__main__':
    app.run(debug=True)