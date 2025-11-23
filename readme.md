# Discord GPT-4o Chatbot

A Discord bot integrated with OpenAI’s GPT-4o model, allowing users to chat with an AI assistant directly within Discord. The bot supports command-based interactions and can be extended to respond to mentions or free-form messages.

---

## Features

- Chat with GPT-4o AI using a Discord command.
- Tracks per-user usage limits (optional).
- Handles errors gracefully when API requests fail.
- Can be extended to respond to bot mentions and general messages.

---

## Prerequisites

- Python 3.10+
- Discord bot token
- OpenAI GPT-4o API key
- `discord.py` library
- `openai` Python SDK
- `python-dotenv` for environment variable management

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YourUsername/discord_chatgpt_bot.git
cd discord_chatgpt_bot

Create a virtual environment:
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

Install dependencies:
pip install -r requirements.txt

Create a .env file with your credentials:
DISCORD_TOKEN=your_discord_bot_token
GPT_4o_api=your_openai_api_key

Usage

Start the bot:
python bot.py

Commands

!chat <message> – Chat with the AI.
Optional: Respond to Mentions

To allow the bot to respond when mentioned (@bot), you can add an on_message event in bot.py as shown in the code examples. This allows more natural interactions without requiring the !chat prefix.

Notes

The bot tracks user messages and can enforce usage limits.

You can modify the temperature and max_tokens parameters in the OpenAI request to adjust AI response style and length.

Ensure your API keys are kept secret and not shared publicly.

License

This project is licensed under the MIT License.

---

If you want, I can also **add an example `requirements.txt`** and a **ready-to-run file structure** so you can just copy-paste everything and run your bot immediately.  

Do you want me to do that?
