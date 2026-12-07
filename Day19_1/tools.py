from langchain_core.tools import tool;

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
