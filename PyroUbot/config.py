import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "200"))

DEVS = list(map(int, os.getenv("DEVS", "6366171269").split()))

API_ID = int(os.getenv("API_ID", "35072823"))

API_HASH = os.getenv("API_HASH", "75ca115d79fd55a9c074537d34d9ce75")

BOT_TOKEN = os.getenv("BOT_TOKEN", "9096890037:AAENvn4_kjikg1C7k_XqKS7IkEn33ODvLW8")

OWNER_ID = int(os.getenv("OWNER_ID", "6366171269"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-4762088128").split()))

RMBG_API = os.getenv("RMBG_API", "a6qxsmMJ3CsNo7HyxuKGsP1o")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://yya242926:UG38321hqIEIzeak@cluster0.l7xru1m.mongodb.net/")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-1005799188611"))
