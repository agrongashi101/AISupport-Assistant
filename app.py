from flask import Flask, render_template, request, Response
from utils.ai_handler import ask_ai
from utils.database import *

import sqlite3
import csv
import io

app = Flask(__name__)

create_db()


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        question = request.form["question"]
        mode = request.form["mode"]

        answer = ask_ai(question, mode)

        save_chat(
            mode,
            question,
            answer
        )

    history = get_history()

    return render_template(
        "index.html",
        history=history
    )


@app.route("/export")
def export_csv():

    conn = sqlite3.connect("chat.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT mode, question, answer, created_at
    FROM chats
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Mode",
        "Question",
        "Answer",
        "Created At"
    ])

    writer.writerows(rows)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment;filename=chat_history.csv"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)