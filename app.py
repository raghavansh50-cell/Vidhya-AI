import os
from flask import Flask, render_template, request, jsonify, session
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "ansh_secret_key_123" # Session secure rakhne ke liye

# Gemini Setup
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="You are a helpful study assistant for students. Help with calculations, summaries, notes, and tests. Be concise and use simple language."
)

@app.route('/')
def index():
    # Naya session shuru hote hi history clear
    session['chat_history'] = []
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    history = session.get('chat_history', [])

    # Gemini ko history ke saath message bhejna
    chat_session = model.start_chat(history=history)
    response = chat_session.send_message(user_input)
    
    # History update karna (current session ke liye)
    history.append({"role": "user", "parts": [user_input]})
    history.append({"role": "model", "parts": [response.text]})
    session['chat_history'] = history

    return jsonify({"reply": response.text})

if __name__ == '__main__':
    app.run(debug=True)
