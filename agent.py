
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.tools import tool

load_dotenv()


@tool
def calculate_percentage(value: float, total: float) -> float:
    """Calculate the percentage of a value relative to a total."""
    if total == 0:
        raise ValueError("Total cannot be zero.")
    return (value / total) * 100


def create_ai_agent():
    model = ChatGoogleGenerativeAI(
        model=os.environ["GEMINI_MODEL"]
    )

    return create_agent(
        model=model,
        tools=[calculate_percentage],
        system_prompt="You are a helpful AI assistant."
    )


def generate_response(user_input):
    agent = create_ai_agent()

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    })

    content = result["messages"][-1].content

    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict)
            and block.get("type") == "text"
        )

    return content


if __name__ == "__main__":
    print("Generative AI Agent")
    question = input("Enter your question: ")
    print(generate_response(question))
