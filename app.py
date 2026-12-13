
import os
import markdown
import bleach
from flask import Flask, request, render_template_string
from agent import generate_response

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generative AI Agent</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #0f172a;
            color: #f8fafc;
            margin: 0;
            padding: 30px 15px;
        }

        .container {
            max-width: 900px;
            margin: auto;
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        h1 {
            font-size: 36px;
            margin-bottom: 10px;
        }

        .subtitle {
            color: #94a3b8;
            line-height: 1.6;
        }

        .tags {
            margin-top: 20px;
        }

        .tag {
            display: inline-block;
            background: #1e293b;
            border: 1px solid #334155;
            color: #93c5fd;
            padding: 7px 12px;
            border-radius: 20px;
            margin: 4px;
            font-size: 13px;
        }

        .card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 18px;
            padding: 25px;
            margin-bottom: 20px;
        }

        textarea {
            width: 100%;
            min-height: 130px;
            background: #0f172a;
            color: white;
            border: 1px solid #475569;
            border-radius: 10px;
            padding: 16px;
            font-size: 16px;
            font-family: inherit;
            resize: vertical;
        }

        textarea:focus {
            outline: 2px solid #60a5fa;
        }

        button {
            border: none;
            border-radius: 8px;
            padding: 12px 20px;
            font-size: 14px;
            cursor: pointer;
            margin: 5px 5px 5px 0;
        }

        .primary {
            background: #2563eb;
            color: white;
        }

        .primary:hover {
            background: #1d4ed8;
        }

        .secondary {
            background: #334155;
            color: white;
        }

        .example {
            background: #0f172a;
            color: #cbd5e1;
            border: 1px solid #475569;
            text-align: left;
        }

        .example:hover {
            background: #334155;
        }

        .response {
            line-height: 1.8;
            overflow-wrap: anywhere;
        }

        .response h1,
        .response h2,
        .response h3 {
            color: #93c5fd;
        }

        .response pre {
            background: #0f172a;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
        }

        .response code {
            color: #93c5fd;
        }

        .response table {
            border-collapse: collapse;
            width: 100%;
        }

        .response td,
        .response th {
            border: 1px solid #475569;
            padding: 8px;
        }

        .response a {
            color: #93c5fd;
        }

        .loading {
            display: none;
            color: #93c5fd;
            margin-top: 15px;
        }

        .spinner {
            display: inline-block;
            width: 18px;
            height: 18px;
            border: 3px solid #475569;
            border-top-color: #60a5fa;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            vertical-align: middle;
        }

        @keyframes spin {
            to {
                transform: rotate(360deg);
            }
        }

        .footer {
            text-align: center;
            color: #94a3b8;
            font-size: 14px;
            line-height: 1.8;
        }

        .footer a {
            color: #60a5fa;
            text-decoration: none;
        }

        @media (max-width: 600px) {
            h1 {
                font-size: 26px;
            }

            .card {
                padding: 16px;
            }
        }
    </style>
</head>

<body>

<div class="container">

    <div class="header">
        <h1>Generative AI Agent</h1>

        <div class="subtitle">
            Intelligent AI Assistant powered by
            Google Gemini and LangChain
        </div>

        <div class="tags">
            <span class="tag">Python</span>
            <span class="tag">Gemini 3.5 Flash-Lite</span>
            <span class="tag">LangChain</span>
            <span class="tag">Flask</span>
            <span class="tag">Function Calling</span>
        </div>
    </div>

    <div class="card">

        <h2>Ask Anything</h2>

        <form method="POST" onsubmit="showLoading()">

            <textarea
                id="question"
                name="question"
                placeholder="Enter your question here..."
                maxlength="4000"
                required>{{ question }}</textarea>

            <br><br>

            <button
                id="generate"
                class="primary"
                type="submit">
                Generate Response
            </button>

            <button
                class="secondary"
                type="button"
                onclick="clearQuestion()">
                Clear
            </button>

            <div id="loading" class="loading">
                <span class="spinner"></span>
                Generating AI response...
            </div>

        </form>

        <h3>Example Prompts</h3>

        <button class="example"
            onclick="setPrompt(this.textContent)">
            Explain Artificial Intelligence in simple words.
        </button>

        <button class="example"
            onclick="setPrompt(this.textContent)">
            What is 6G communication?
        </button>

        <button class="example"
            onclick="setPrompt(this.textContent)">
            Calculate the percentage of 450 out of 600.
        </button>

        <button class="example"
            onclick="setPrompt(this.textContent)">
            Explain how a GaN HEMT works.
        </button>

    </div>

    {% if response %}

    <div class="card" id="responseCard">

        <h2>AI Response</h2>

        <div class="response" id="answer">
            {{ response | safe }}
        </div>

        <button
            class="secondary"
            onclick="copyResponse(this)">
            Copy Response
        </button>

    </div>

    {% endif %}

    <div class="footer">
        Developed by <strong>Mrunal Mandar D</strong>
        <br>
        Electronics and Communication Engineering
        <br>
        <a href="https://github.com/mrunalmandar/generative-ai-agent-google-cloud"
           target="_blank" rel="noopener noreferrer">
            View Project on GitHub
        </a>
    </div>

</div>

<script>
    function setPrompt(text) {
        document.getElementById("question").value = text.trim();
        document.getElementById("question").focus();
    }

    function clearQuestion() {
        document.getElementById("question").value = "";

        const response = document.getElementById("responseCard");

        if (response) {
            response.remove();
        }

        document.getElementById("question").focus();
    }

    function showLoading() {
        document.getElementById("loading").style.display = "block";
        document.getElementById("generate").disabled = true;
    }

    async function copyResponse(button) {
        const text = document.getElementById("answer").innerText;

        try {
            await navigator.clipboard.writeText(text);
            button.textContent = "Copied!";
        } catch (error) {
            button.textContent = "Copy failed";
        }
    }
</script>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    response = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if len(question) > 4000:
            response = "Please enter a shorter question."

        elif question:
            try:
                answer = generate_response(question)

                formatted = markdown.markdown(
                    answer,
                    extensions=["fenced_code", "tables"]
                )

                response = bleach.clean(
                    formatted,
                    tags=[
                        "p", "br", "strong", "em",
                        "h1", "h2", "h3", "h4",
                        "h5", "h6", "ul", "ol",
                        "li", "pre", "code", "blockquote",
                        "hr", "table", "thead", "tbody",
                        "tr", "th", "td", "a"
                    ],
                    attributes={"a": ["href", "title"]},
                    protocols=["http", "https"],
                    strip=True
                )

            except Exception:
                app.logger.exception("AI generation failed")
                response = "Unable to generate a response. Please try again."

    return render_template_string(
        HTML,
        question=question,
        response=response
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="127.0.0.1", port=port, debug=False)
