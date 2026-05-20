import os
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from openai import OpenAI

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if not TELEGRAM_BOT_TOKEN:
    raise RuntimeError("Missing TELEGRAM_BOT_TOKEN in .env")

if not OPENAI_API_KEY:
    raise RuntimeError("Missing OPENAI_API_KEY in .env")

client = OpenAI(api_key=OPENAI_API_KEY)
router = Router()


SYSTEM_PROMPT = """
You are an elite AI growth strategist for Web3, SaaS, creators, and startups.
Generate practical, punchy, high-converting marketing content.
Avoid hype that sounds scammy. Be clear, persuasive, and useful.
"""


def ask_ai(task: str, user_input: str) -> str:
    prompt = f"""
Task: {task}

User topic:
{user_input}

Output rules:
- Make it ready to copy and paste.
- Use strong hooks.
- Keep it concise.
- Use simple language.
- Include CTA when useful.
"""

    response = client.responses.create(
        model=OPENAI_MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )

    return response.output_text.strip()


def get_text_after_command(message: Message, command: str) -> str:
    text = message.text or ""
    content = text.replace(command, "", 1).strip()
    return content


async def generate_or_help(message: Message, command: str, task: str, example: str):
    user_input = get_text_after_command(message, command)

    if not user_input:
        await message.answer(f"Send it like this:\n\n{example}")
        return

    await message.answer("Generating...")

    try:
        result = ask_ai(task, user_input)
        await message.answer(result[:4000])
    except Exception as e:
        await message.answer(f"Error: {str(e)}")


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "AI Growth Bot MVP\n\n"
        "Use these commands:\n\n"
        "/tweet your topic\n"
        "/thread your topic\n"
        "/telegram your topic\n"
        "/meme your topic\n"
        "/campaign your topic\n\n"
        "Example:\n"
        "/tweet launch of an AI Growth OS for Web3 projects"
    )


@router.message(Command("tweet"))
async def tweet(message: Message):
    await generate_or_help(
        message,
        "/tweet",
        "Create 5 viral X/Twitter post options for this topic.",
        "/tweet launch of an AI Growth OS for Web3 projects",
    )


@router.message(Command("thread"))
async def thread(message: Message):
    await generate_or_help(
        message,
        "/thread",
        "Create a 7-post X/Twitter thread for this topic with hook, body, and CTA.",
        "/thread how Web3 projects can grow faster with AI",
    )


@router.message(Command("telegram"))
async def telegram_post(message: Message):
    await generate_or_help(
        message,
        "/telegram",
        "Create 3 Telegram community posts for this topic: announcement, hype post, and pinned message.",
        "/telegram presale announcement for an AI marketing token",
    )


@router.message(Command("meme"))
async def meme(message: Message):
    await generate_or_help(
        message,
        "/meme",
        "Generate 10 meme ideas for this topic. Include meme format, caption, and visual concept.",
        "/meme crypto founders trying to market without a content team",
    )


@router.message(Command("campaign"))
async def campaign(message: Message):
    await generate_or_help(
        message,
        "/campaign",
        "Create a 7-day growth campaign plan for this topic, including tweets, Telegram posts, and meme angles.",
        "/campaign launch plan for a Web3 AI SaaS platform",
    )


@router.message()
async def fallback(message: Message):
    await message.answer(
        "Choose one command:\n\n"
        "/tweet topic\n"
        "/thread topic\n"
        "/telegram topic\n"
        "/meme topic\n"
        "/campaign topic"
    )


async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())