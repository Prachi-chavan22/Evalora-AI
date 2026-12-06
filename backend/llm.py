import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Retrieve API key and model name
api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# Validate API key
if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env file")

# Initialize LLM
llm = ChatGroq(
    api_key=api_key,
    model=model_name,
    temperature=0.3,
    max_retries=2
)

# Test LLM connection
if __name__ == "__main__":
    response = llm.invoke(
        "Generate one technical interview question for an AI Engineer."
    )

    print(response.content)