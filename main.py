"""
Main entry point for the Telegram bot.
Initializes bot, dispatcher, and starts polling.
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher

from app.config import BOT_TOKEN
from app.database.engine import init_db
from app.handlers import user, admin

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """
    Main function to start the bot.
    """
    # Initialize database
    await init_db()
    
    # Create bot and dispatcher instances
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    # Register routers
    dp.include_router(user.router)
    dp.include_router(admin.router)
    
    logger.info("🚀 Bot starting...")
    
    # Start polling
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Bot stopped by user")
