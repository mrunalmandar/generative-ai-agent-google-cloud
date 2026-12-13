import os
from flask import Flask, request, render_template_string
from agent import generate_response

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Generative AI Agent</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f0f4f8;
            padding: 40px;
        }
        .container {
            max-width: 700px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
        }
        textarea {
            width: 95%;
            padding: 12px;
            font-size: 16px;
        }
        button {
            background: #4285F4;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        .response {
            background: #e8f0fe;
            padding: 20px;
            margin-top: 20px;
            border-radius: 8px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Generative AI Agent</h1>
        <p>Powered by Google Gemini and LangChain</p>

        <form method="POST">
            <textarea name="question" rows="4"
                placeholder="Ask me anything..."
                required>{{ question }}</textarea>
            <br><br>
            <button type="submit">Generate Response</button>
        </form>

        {% if answer %}
        <div class="response">
            <h3>AI Response</h3>
            {{ answer }}
        </div>
        {% endif %}

        <p>Developed by Mrunal Mandar D</p>
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if question:
            try:
                answer = generate_response(question)
            except Exception:
                app.logger.exception("AI request failed")
                answer = "Unable to generate a response. Please try again."

    return render_template_string(
        HTML, answer=answer, question=question
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8080)),
        debug=False
    )
