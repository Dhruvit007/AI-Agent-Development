from langchain_core.tools import tool;
from retriever import retriver

@tool
def current_time()->str:
    """Return date and time."""
    from datetime import datetime

    return datetime.now().strftime("%d-%m-%y %H:%M:%S")

import random

@tool
def roll_dice():
    """Return a random number between 1 and 6."""

    return random.randint(1, 6)

import secrets
import string

@tool
def generate_password(length=12):
    """Generate a secure random password."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password

@tool
def search_knowledge(question: str) -> str:
    """Search the local knowledge base containing the 'Microservices using ASP.NET Core Web API' PDF. Always use this tool when asked about microservices, ASP.NET Core, skills, or course topics."""
    documents = retriver.invoke(question)
    return "\n\n".join(document.page_content for document in documents)
