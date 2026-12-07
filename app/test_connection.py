
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from tavily import TavilyClient

# Find .env file from project root
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

print("ENV file found:", ENV_PATH.exists())

# Load environment variables
load_dotenv(dotenv_path=ENV_PATH, override=True)

groq_key = os.getenv("GROQ_API_KEY")
tavily_key = os.getenv("TAVILY_API_KEY")

print("Groq loaded:", bool(groq_key))
print("Tavily loaded:", bool(tavily_key))

if not groq_key or not tavily_key:
    raise ValueError("API keys missing! Check your .env file.")

# Test Groq
print("\nTesting Groq API...")

groq_client = Groq(api_key=groq_key)

response = groq_client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "user", "content": "Say hello in one sentence."}
    ]
)

print("GROQ SUCCESS!")
print(response.choices[0].message.content)

# Test Tavily
print("\nTesting Tavily API...")

tavily_client = TavilyClient(api_key=tavily_key)

results = tavily_client.search(
    query="Reliance Industries official company website",
    max_results=2
)

print("TAVILY SUCCESS!")

for result in results.get("results", []):
    print("Title:", result.get("title"))
    print("URL:", result.get("url"))

print("\nALL API CONNECTIONS WORKING!")

