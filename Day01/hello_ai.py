from openai import OpenAI
from dotenv import load_dotenv
import os

#load configuration from .env file
load_dotenv()

#create a client which communicate with Ollama
client  = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

#send question to the AI model



response = client.chat.completions.create(
    model = os.getenv("MODEL"),
    messages  = [
        {
            "role": "user",
            "content": "What is Artificial Intelligence?"
        }
    ]
)

# Display the response
print(response.choices[0].message.content)