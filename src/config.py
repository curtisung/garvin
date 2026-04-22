from dotenv import load_dotenv
from os import getenv

load_dotenv()

DISCORD_BOT_TOKEN = getenv("DISCORD_BOT_TOKEN")
APP_ID = getenv("APP_ID")
PUBLIC_KEY = getenv("PUBLIC_KEY")