# Generative AI Agent on Google Cloud

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google_Gemini-886FBF?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

## Project Overview

A Generative AI-powered intelligent assistant developed using Python, Google Gemini, LangChain and Flask.

The application processes natural language queries, generates AI-powered responses and executes custom tools through function calling.

The application has been successfully implemented and tested locally, with Google Cloud Run deployment planned as the next stage.

## Application Demo

![Generative AI Agent Demo](application-demo.png)

## Key Features

- Natural language query processing
- Google Gemini 3.5 Flash-Lite integration
- LangChain-based AI agent orchestration
- Custom function calling
- Percentage calculation tool
- Interactive dark-mode web interface
- Markdown-formatted AI responses
- Predefined example prompts
- Copy response functionality
- Clear input functionality
- Environment-based API key configuration
- Docker configuration for cloud deployment

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Gemini 3.5 Flash-Lite | Generative AI model |
| Google Gemini API | AI model integration |
| LangChain | AI agent orchestration |
| Flask | Web application backend |
| HTML, CSS, JavaScript | User interface |
| Markdown | Response formatting |
| Bleach | HTML sanitization |
| Python-dotenv | Environment configuration |
| Docker | Containerization configuration |
| Google Cloud Run | Planned cloud deployment |
| Vertex AI | Future cloud integration |
| GitHub | Version control and documentation |

## System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Flask Web Application]
    B --> C[LangChain AI Agent]
    C --> D[Google Gemini API]
    D --> E{Tool Required?}
    E -->|Yes| F[Custom Python Tool]
    F --> C
    E -->|No| G[AI Response]
    G --> H[Markdown Formatting]
    H --> I[Web Interface]
```

## Function Calling

The AI agent integrates a custom Python percentage calculation tool.

Example input:

Calculate the percentage of 450 out of 600.

Output:

450 out of 600 is 75%.

Tool execution was verified through the LangChain agent message logs.

## Project Structure

```text
generative-ai-agent-google-cloud/
├── agent.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── Dockerfile
├── application-demo.png
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mrunalmandar/generative-ai-agent-google-cloud.git
cd generative-ai-agent-google-cloud
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
PORT=8080
```

Replace the placeholder with your own Google Gemini API key in your local `.env` file.

### 6. Run the application

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:8080

## Example Prompts

- Explain Artificial Intelligence in simple words.
- What is 6G communication?
- Calculate the percentage of 450 out of 600.
- Explain how a GaN HEMT works.

## Project Status

Local development and testing completed. Cloud deployment pending.

- [x] Repository initialization
- [x] Python environment configuration
- [x] Google Gemini API integration
- [x] LangChain AI agent implementation
- [x] Custom function calling
- [x] Flask application development
- [x] Dark-mode user interface
- [x] Local application testing
- [x] Function calling verification
- [x] Application demo and documentation
- [ ] Docker container testing
- [ ] Google Cloud Run deployment
- [ ] Vertex AI integration

## Learning Outcomes

- Generative AI and Large Language Models
- AI agent development and orchestration
- Function calling and tool integration
- Python application development
- Flask web development
- Prompt engineering
- API integration
- Environment variable management
- Debugging and application testing
- Git and GitHub
- Introduction to containerization

## Future Enhancements

- Deploy the application using Google Cloud Run.
- Explore Vertex AI integration.
- Implement conversation memory.
- Integrate additional custom tools.
- Explore Retrieval-Augmented Generation (RAG).
- Add authentication and rate limiting.
- Improve response streaming and user experience.

## Security

API keys and sensitive credentials must be stored locally in the `.env` file.

The `.env` file must not be uploaded to GitHub.

The `.env.example` file contains placeholder values only.

## Author

**Mrunal Mandar D**

B.E. Electronics and Communication Engineering (2027)

Global Academy of Technology, Bengaluru, India

[GitHub Profile](https://github.com/mrunalmandar)
