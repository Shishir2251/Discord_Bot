from azure.ai.inference import ChatCompletionsClient
from azure.core.credentials import AzureKeyCredential
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# ---------------------------
# Load environment variables
# ---------------------------
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GITHUB_TOKEN = os.getenv("grok_mini")  # GitHub Models token
MODEL_NAME = "grok-3-mini"
ENDPOINT = "https://models.github.ai/inference"

# ---------------------------
# Initialize GitHub Models client
# ---------------------------
client = ChatCompletionsClient(
    endpoint=ENDPOINT,
    credential=AzureKeyCredential(GITHUB_TOKEN)
)

# ---------------------------
# Discord bot setup
# ---------------------------
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ---------------------------
# Memory & token limit setup
# ---------------------------
user_memory = {}
MAX_MEMORY_MESSAGES = 20   # maximum messages to store
MAX_TOKENS = 3000          # rough token limit for model

# ---------------------------
# Helper functions
# ---------------------------
def split_message(text, limit=2000):
    """Split a long message into Discord-safe chunks."""
    return [text[i:i + limit] for i in range(0, len(text), limit)]

def count_tokens(messages):
    """Rough token estimate: 1 token ≈ 4 chars"""
    return sum(len(m["content"]) // 4 for m in messages)

def trim_memory_by_tokens(messages):
    """Remove oldest messages until under token limit"""
    while count_tokens(messages) > MAX_TOKENS and len(messages) > 1:
        # Keep system message, remove oldest user/assistant message
        messages.pop(1)
    return messages

# ---------------------------
# Discord Events
# ---------------------------
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user in message.mentions:
        user_id = message.author.id
        prompt = message.content.replace(f"<@{bot.user.id}>", "").strip()

        if not prompt:
            await message.channel.send("💬 Please include a message after mentioning me!")
            return

        await message.channel.send("🧠 Thinking...")

        # Initialize memory if first message
        if user_id not in user_memory:
            user_memory[user_id] = [
                {"role": "system", "content": "You are a helpful AI assistant for Discord."}
            ]

        # Add user message
        user_memory[user_id].append({"role": "user", "content": prompt})

        # Keep recent messages (count-based)
        user_memory[user_id] = user_memory[user_id][-MAX_MEMORY_MESSAGES:]

        # Trim memory by token limit
        user_memory[user_id] = trim_memory_by_tokens(user_memory[user_id])

        try:
            # ✅ Call GitHub Models API
            completion = client.complete(
                model=MODEL_NAME,
                messages=user_memory[user_id]
            )

            choice = completion.choices[0]
            reply = choice.message.get("content", "").strip() if choice.message else None

            if not reply:
                await message.channel.send("⚠️ Model returned an empty response.")
                return

            # Add assistant reply to memory
            user_memory[user_id].append({"role": "assistant", "content": reply})

            # Send message safely in chunks
            for chunk in split_message(reply):
                await message.channel.send(chunk)

        except Exception as e:
            print("❌ Error:", e)
            await message.channel.send("Sorry, I couldn’t process that request right now.")

    await bot.process_commands(message)

# ---------------------------
# Run the bot
# ---------------------------
bot.run(DISCORD_TOKEN)
