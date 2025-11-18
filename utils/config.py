# utils/config.py
import os


BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("TOKEN is required")
  
ids = os.getenv("ALLOWED_IDS", "")
ALLOWED_IDS = {int(x) for x in ids.split(",") if x.strip()}
def is_authorized(chat_id):
    return chat_id in ALLOWED_IDS
  
TARGET_GROUP_ID = int(os.getenv(ALLOWED_IDS, "0"))
BOT_USERNAME = os.getenv("BOT_USERNAME", "bot")

# 驗證
if TARGET_GROUP_ID == 0:
    raise ValueError("TARGET_GROUP_ID is required")

# Gemini 變數（新命名）
BOT_GEMINI_FOC_KEY = os.getenv("BOT_GEMINI_FOC_KEY")
GEMINI_URI = os.getenv("GEMINI_URI", "https://generativelanguage.googleapis.com")

# 驗證
if not all([BOT_TOKEN, BOT_GEMINI_FOC_KEY]):
    raise ValueError("缺少 BOT_TOKEN 或 BOT_GEMINI_FOC_KEY")

if TARGET_GROUP_ID == 0:
    raise ValueError("TARGET_GROUP_ID 必須設定")

# 輸出供其他模組使用
__all__ = [
    "BOT_TOKEN", "TARGET_GROUP_ID", "BOT_USERNAME",
    "BOT_GEMINI_FOC_KEY", "GEMINI_URI"
]
