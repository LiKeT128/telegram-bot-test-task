"""
Configuration loader for the Telegram bot.
Loads and validates environment variables from .env file.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Bot configuration
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID"))
ADMIN_USER_ID = int(os.getenv("ADMIN_USER_ID"))

# Database configuration
DATABASE_PATH = "data/bot_database.db"

# Validate required environment variables
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in .env file")
if not ADMIN_CHAT_ID:
    raise ValueError("ADMIN_CHAT_ID is not set in .env file")
