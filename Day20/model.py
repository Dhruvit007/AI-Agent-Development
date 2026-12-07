from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

OLLMA_BASE_URL = os.getenv("OLLAMA_BASE_URL","http://localhost:11434")

model = ChatOllama(
    model = os.getenv("MODEL","qwen3:1.7b") ,
    base_url= OLLMA_BASE_URL
)