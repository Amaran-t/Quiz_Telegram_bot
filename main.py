import asyncio
from app.bot import bot, dp
from app.db import init_db
from app.handlers.start import router as start_router
from app.handlers.quiz import router as quiz_router

async def main():
    await init_db()
    dp.include_router(start_router)
    dp.include_router(quiz_router)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
