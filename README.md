# AI Growth Telegram Bot MVP

A simple Telegram bot that generates:
- Tweets
- Threads
- Telegram posts
- Meme ideas
- Basic campaign plans

## Setup

1. Create a Telegram bot with @BotFather and copy your bot token.
2. Create an OpenAI API key.
3. Copy `.env.example` to `.env` and fill in your keys.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the bot:

```bash
python bot.py
```

## Commands

- `/start` - show menu
- `/tweet your topic`
- `/thread your topic`
- `/telegram your topic`
- `/meme your topic`
- `/campaign your topic`

Example:

```text
/tweet launch of a Web3 AI marketing platform for token projects
```