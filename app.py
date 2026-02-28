from flask import Flask, render_template, request, jsonify
import sqlite3
from chatbot import get_response

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute('''
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT,
            bot_response TEXT
        )
    ''')
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.form["msg"]
    response = get_response(user_input)

    conn = sqlite3.connect("database.db")
    conn.execute("INSERT INTO chats (user_input, bot_response) VALUES (?, ?)", (user_input, response))
    conn.commit()
    conn.close()

    return jsonify(response=response)

if __name__ == "__main__":
    app.run(debug=True) 