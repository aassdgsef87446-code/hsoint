"""
𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐁𝐎𝐓 𝐕𝐄𝐑𝐒𝐈𝐎𝐍 𝟑.𝟏
𝐀𝐔𝐓𝐎-𝐑𝐄𝐂𝐎𝐕𝐄𝐑𝐘 𝐒𝐘𝐒𝐓𝐄𝐌 & 𝐓𝐈𝐄𝐑 𝐌𝐀𝐍𝐀𝐆𝐄𝐌𝐄𝐍𝐓
𝐅𝐎𝐍𝐓 𝐒𝐓𝐘𝐋𝐄: 𝐌𝐀𝐓𝐇𝐄𝐌𝐀𝐓𝐈𝐂𝐀𝐋 𝐁𝐎𝐋𝐃 𝐒𝐀𝐍𝐒-𝐒𝐄𝐑𝐈𝐅
"""

import importlib
import os
import site
import subprocess
import sys


# ✅ 𝐀𝐮𝐭𝐨-𝐢𝐧𝐬𝐭𝐚𝐥𝐥 𝐦𝐢𝐬𝐬𝐢𝐧𝐠 𝐦𝐨𝐝𝐮𝐥𝐞𝐬
def auto_install(import_name, package_name=None):
    package_name = package_name or import_name
    try:
        __import__(import_name)
    except ModuleNotFoundError:
        print(f"📦 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐢𝐧𝐠 𝐦𝐢𝐬𝐬𝐢𝐧𝐠 𝐩𝐚𝐜𝐤𝐚𝐠𝐞: {package_name} ...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
            site.addsitedir(site.getusersitepackages())
            importlib.invalidate_caches()
            importlib.import_module(import_name)
            print(f"✅ 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐞𝐝: {package_name}")
        except Exception as exc:
            print(f"⚠️ 𝐒𝐤𝐢𝐩𝐩𝐞𝐝/𝐟𝐚𝐢𝐥𝐞𝐝 𝐚𝐮𝐭𝐨-𝐢𝐧𝐬𝐭𝐚𝐥𝐥 𝐟𝐨𝐫 {package_name}: {exc}")


# 𝐀𝐮𝐭𝐨-𝐢𝐧𝐬𝐭𝐚𝐥𝐥 𝐫𝐞𝐪𝐮𝐢𝐫𝐞𝐝 𝐦𝐨𝐝𝐮𝐥𝐞𝐬
for import_name, package_name in [
    ("telebot", "pyTelegramBotAPI"),
    ("psutil", "psutil"),
    ("requests", "requests"),
    ("flask", "Flask"),
    ("qrcode", "qrcode"),
    ("PIL", "Pillow"),
    ("cryptography", "cryptography"),
    ("aiohttp", "aiohttp"),
    ("dotenv", "python-dotenv"),
    ("pymongo", "pymongo"),
    ("fitz", "pymupdf"),
    ("phonenumbers", "phonenumbers"),
    ("ddddocr", "ddddocr"),
]:
    auto_install(import_name, package_name)

# --- 𝐀𝐟𝐭𝐞𝐫 𝐚𝐮𝐭𝐨-𝐢𝐧𝐬𝐭𝐚𝐥𝐥, 𝐢𝐦𝐩𝐨𝐫𝐭 𝐚𝐥𝐥 𝐦𝐨𝐝𝐮𝐥𝐞𝐬 𝐬𝐚𝐟𝐞𝐥𝐲 ---
import atexit
import base64
import hashlib
from io import BytesIO
import json
import logging
import random
import re
import shutil
import signal
import sqlite3
import string
import tempfile
from threading import Thread
import threading
import time
import zipfile
from cryptography.fernet import Fernet
from datetime import datetime, timedelta
from flask import Flask
import psutil
import qrcode
import requests
import telebot
from telebot import types

app = Flask("")


@app.route("/")
def home():
    return "𝐈'𝐦 𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐁𝐎𝐓"


def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


def keep_alive():
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()
    print("✅ 𝐅𝐥𝐚𝐬𝐤 𝐊𝐞𝐞𝐩-𝐀𝐥𝐢𝐯𝐞 𝐬𝐞𝐫𝐯𝐞𝐫 𝐬𝐭𝐚𝐫𝐭𝐞𝐝.")


# ================================
# 𝐂𝐎𝐍𝐅𝐈𝐆𝐔𝐑𝐀𝐓𝐈𝐎𝐍
# ================================
TOKEN = os.environ.get("BOT_TOKEN", "8849734958:AAH_DrCDkjD6QJSVeSYGH1UGJYatLO0qwFQ").strip()
try:
    ADMIN_ID = int(os.environ.get("ADMIN_ID", "8337013809").strip())
except (TypeError, ValueError):
    raise SystemExit("❌ ADMIN_ID must be a numeric Telegram user ID.")
OWNER_ID = ADMIN_ID

if TOKEN == "PUT_YOUR_BOT_TOKEN_HERE" or not TOKEN:
    raise SystemExit("❌ BOT_TOKEN environment variable not set. Set it before running the bot.")
if ADMIN_ID <= 0:
    raise SystemExit("❌ ADMIN_ID environment variable not set. Set it to your Telegram user ID before running the bot.")


# 𝐅𝐨𝐥𝐝𝐞𝐫 𝐬𝐞𝐭𝐮𝐩
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_BOTS_DIR = os.path.join(BASE_DIR, "hosting_uploads")
HOSTING_DATA_DIR = os.path.join(BASE_DIR, "hosting_data")
DATABASE_PATH = os.path.join(HOSTING_DATA_DIR, "hosting_bot.db")
RUNNING_SCRIPTS_DB = os.path.join(HOSTING_DATA_DIR, "running_scripts.json")

# 𝐓𝐈𝐄𝐑 𝐒𝐘𝐒𝐓𝐄𝐌
TIER_SYSTEM = {
    "free": {
        "name": "𝐅𝐑𝐄𝐄",
        "upload_limit": 3,
        "max_file_size": 50 * 1024 * 1024,
        "icon": "🎫",
        "color": "#2ecc71",
        "auto_restart": False,
    },
    "premium": {
        "name": "𝐏𝐑𝐄𝐌𝐈𝐔𝐌",
        "upload_limit": 10,
        "max_file_size": 200 * 1024 * 1024,
        "icon": "⭐",
        "color": "#f39c12",
        "auto_restart": True,
    },
    "owner": {
        "name": "𝐎𝐖𝐍𝐄𝐑",
        "upload_limit": float("inf"),
        "max_file_size": float("inf"),
        "icon": "👑",
        "color": "#e74c3c",
        "auto_restart": True,
    },
}

os.makedirs(UPLOAD_BOTS_DIR, exist_ok=True)
os.makedirs(HOSTING_DATA_DIR, exist_ok=True)

bot = telebot.TeleBot(TOKEN, use_class_middlewares=True)

# ================================
# 🔒 𝐏𝐄𝐑𝐒𝐎𝐍𝐀𝐋-𝐔𝐒𝐄 𝐋𝐎𝐂𝐊
# ================================
from telebot.handler_backends import BaseMiddleware, CancelUpdate


class OwnerOnlyMiddleware(BaseMiddleware):
    def __init__(self):
        super().__init__()
        self.update_types = ["message", "callback_query"]

    def pre_process(self, update, data):
        user = getattr(update, "from_user", None)
        if user is None or user.id not in admin_ids:
            try:
                if hasattr(update, "text") or hasattr(update, "document"):
                    bot.reply_to(update, "🔒 𝐓𝐡𝐢𝐬 𝐛𝐨𝐭 𝐢𝐬 𝐩𝐫𝐢𝐯𝐚𝐭𝐞 𝐚𝐧𝐝 𝐥𝐨𝐜𝐤𝐞𝐝 𝐭𝐨 𝐢𝐭𝐬 𝐨𝐰𝐧𝐞𝐫 𝐨𝐧𝐥𝐲.")
                else:
                    bot.answer_callback_query(update.id, "🔒 𝐍𝐨𝐭 𝐚𝐮𝐭𝐡𝐨𝐫𝐢𝐳𝐞𝐝.", show_alert=True)
            except Exception:
                pass
            return CancelUpdate()
        return None

    def post_process(self, update, data, exception=None):
        pass


bot.setup_middleware(OwnerOnlyMiddleware())

bot_scripts = {}
user_subscriptions = {}
user_files = {}
active_users = set()
admin_ids = {ADMIN_ID, OWNER_ID}
bot_locked = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# ================================
# 𝐅𝐎𝐍𝐓 𝐂𝐎𝐍𝐕𝐄𝐑𝐒𝐈𝐎𝐍 𝐅𝐔𝐍𝐂𝐓𝐈𝐎𝐍𝐒
# ================================
def convert_to_bold_uppercase(text: str) -> str:
    bold_mapping = {
        "A": "𝐀", "B": "𝐁", "C": "𝐂", "D": "𝐃", "E": "𝐄", "F": "𝐅", "G": "𝐆",
        "H": "𝐇", "I": "𝐈", "J": "𝐉", "K": "𝐊", "L": "𝐋", "M": "𝐌", "N": "𝐍",
        "O": "𝐎", "P": "𝐏", "Q": "𝐐", "R": "𝐑", "S": "𝐒", "T": "𝐓", "U": "𝐔",
        "V": "𝐕", "W": "𝐖", "X": "𝐗", "Y": "𝐘", "Z": "𝐙",
        "a": "𝐚", "b": "𝐛", "c": "𝐜", "d": "𝐝", "e": "𝐞", "f": "𝐟", "g": "𝐠",
        "h": "𝐡", "i": "𝐢", "j": "𝐣", "k": "𝐤", "l": "𝐥", "m": "𝐦", "n": "𝐧",
        "o": "𝐨", "p": "𝐩", "q": "𝐪", "r": "𝐫", "s": "𝐬", "t": "𝐭", "u": "𝐮",
        "v": "𝐯", "w": "𝐰", "x": "𝐱", "y": "𝐲", "z": "𝐳",
        "0": "𝟎", "1": "𝟏", "2": "𝟐", "3": "𝟑", "4": "𝟒", "5": "𝟓", "6": "𝟔",
        "7": "𝟕", "8": "𝟖", "9": "𝟗",
        " ": " ", "!": "!", "@": "@", "#": "#", "$": "$", "%": "%", "^": "^",
        "&": "&", "*": "*", "(": "(", ")": ")", "-": "-", "_": "_", "=": "=",
        "+": "+", "[": "[", "]": "]", "{": "{", "}": "}", "\\": "\\", "|": "|",
        ";": ";", ":": ":", "'": "'", '"': '"', ",": ",", ".": ".", "<": "<",
        ">": ">", "/": "/", "?": "?", "`": "`", "~": "~",
    }
    return "".join(bold_mapping.get(char, char) for char in str(text))


B = convert_to_bold_uppercase


# ================================
# 𝐀𝐍𝐈𝐌𝐀𝐓𝐈𝐎𝐍 𝐏𝐑𝐎𝐆𝐑𝐄𝐒𝐒 𝐒𝐘𝐒𝐓𝐄𝐌
# ================================
class ProgressAnimation:
    @staticmethod
    def execute_animation():
        return [
            B("𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▱▱▱▱▱▱▱▱▱▱] 0%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▱▱▱▱▱▱▱▱▱] 10%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▱▱▱▱▱▱▱▱] 20%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▱▱▱▱▱▱▱] 30%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▱▱▱▱▱▱] 40%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▰▱▱▱▱▱] 50%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▱▱▱▱] 60%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▰▱▱▱] 70%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▰▰▱▱] 80%"),
            B("⚡ 𝐄𝐱𝐞𝐜𝐮𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▰▰▰▱] 90%"),
            B("✅ 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞: [▰▰▰▰▰▰▰▰▰▰] 100%"),
        ]

    @staticmethod
    def upload_animation():
        return [
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠: [▱▱▱▱▱▱▱▱▱▱] 0%"),
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠: [▰▱▱▱▱▱▱▱▱▱] 25%"),
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠: [▰▰▰▱▱▱▱▱▱▱] 50%"),
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠: [▰▰▰▰▰▰▱▱▱▱] 75%"),
            B("✅ 𝐔𝐩𝐥𝐨𝐚𝐝 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞: [▰▰▰▰▰▰▰▰▰▰] 100%"),
        ]

    @staticmethod
    def recovery_animation():
        return [
            B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲: [▱▱▱▱▱▱▱▱▱▱] 0%"),
            B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲: [▰▰▱▱▱▱▱▱▱▱] 20%"),
            B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲: [▰▰▰▰▱▱▱▱▱▱] 40%"),
            B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲: [▰▰▰▰▰▰▱▱▱▱] 60%"),
            B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲: [▰▰▰▰▰▰▰▰▱▱] 80%"),
            B("✅ 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐲 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞: [▰▰▰▰▰▰▰▰▰▰] 100%"),
        ]

    @staticmethod
    def restart_animation():
        return [
            B("🔄 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠: [▱▱▱▱▱▱▱▱▱▱] 0%"),
            B("🔄 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠: [▰▰▱▱▱▱▱▱▱▱] 20%"),
            B("🔄 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠: [▰▰▰▰▱▱▱▱▱▱] 40%"),
            B("🔄 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▱▱▱▱] 60%"),
            B("🔄 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠: [▰▰▰▰▰▰▰▰▱▱] 80%"),
            B("✅ 𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐞𝐝: [▰▰▰▰▰▰▰▰▰▰] 100%"),
        ]


# ================================
# 𝐀𝐔𝐓𝐎-𝐑𝐄𝐂𝐎𝐕𝐄𝐑𝐘 𝐒𝐘𝐒𝐓𝐄𝐌
# ================================
class AutoRecoverySystem:
    def __init__(self):
        self.running_scripts_file = RUNNING_SCRIPTS_DB

    def save_running_script(self, user_id: int, file_name: str, file_path: str, process_pid: int):
        try:
            with DB_LOCK:
                if os.path.exists(self.running_scripts_file):
                    with open(self.running_scripts_file, "r") as f:
                        data = json.load(f)
                else:
                    data = {"running_scripts": []}

            data["running_scripts"] = [
                script
                for script in data["running_scripts"]
                if not (script["user_id"] == user_id and script["file_name"] == file_name)
            ]

            data["running_scripts"].append({
                "user_id": user_id,
                "file_name": file_name,
                "file_path": file_path,
                "process_pid": process_pid,
                "start_time": datetime.now().isoformat(),
                "status": "running",
                "last_updated": datetime.now().isoformat(),
            })

            with open(self.running_scripts_file, "w") as f:
                json.dump(data, f, indent=4)

            logger.info(f"💾 𝐒𝐚𝐯𝐞𝐝 𝐫𝐮𝐧𝐧𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {user_id}/{file_name}")
        except Exception as e:
            logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐬𝐚𝐯𝐢𝐧𝐠 𝐫𝐮𝐧𝐧𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {e}")

    def remove_running_script(self, user_id: int, file_name: str):
        try:
            if os.path.exists(self.running_scripts_file):
                with open(self.running_scripts_file, "r") as f:
                    data = json.load(f)

                initial_count = len(data["running_scripts"])
                data["running_scripts"] = [
                    script
                    for script in data["running_scripts"]
                    if not (script["user_id"] == user_id and script["file_name"] == file_name)
                ]

                if len(data["running_scripts"]) < initial_count:
                    with open(self.running_scripts_file, "w") as f:
                        json.dump(data, f, indent=4)
                    logger.info(f"🗑️ 𝐑𝐞𝐦𝐨𝐯𝐞𝐝 𝐫𝐮𝐧𝐧𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {user_id}/{file_name}")
        except Exception as e:
            logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐫𝐞𝐦𝐨𝐯𝐢𝐧𝐠 𝐫𝐮𝐧𝐧𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {e}")

    def recover_all_scripts(self):
        try:
            if not os.path.exists(self.running_scripts_file):
                logger.info("📭 𝐍𝐨 𝐫𝐮𝐧𝐧𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭𝐬 𝐭𝐨 𝐫𝐞𝐜𝐨𝐯𝐞𝐫")
                return []

            with open(self.running_scripts_file, "r") as f:
                data = json.load(f)

            recovered = []
            for script in data.get("running_scripts", []):
                try:
                    user_id = script["user_id"]
                    file_name = script["file_name"]
                    file_path = safe_user_file_path(user_id, file_name)

                    if not file_path or not os.path.exists(file_path):
                        logger.warning(f"⚠️ 𝐅𝐢𝐥𝐞 𝐧𝐨𝐭 𝐟𝐨𝐮𝐧𝐝 𝐟𝐨𝐫 𝐫𝐞𝐜𝐨𝐯𝐞𝐫𝐲: {file_path}")
                        continue

                    if not any(fname == file_name for fname, _ in user_files.get(user_id, [])):
                        logger.warning(f"⚠️ 𝐔𝐬𝐞𝐫 {user_id} 𝐧𝐨 𝐥𝐨𝐧𝐠𝐞𝐫 𝐡𝐚𝐬 𝐟𝐢𝐥𝐞: {file_name}")
                        continue

                    tier = get_user_tier(user_id)
                    if not TIER_SYSTEM[tier]["auto_restart"]:
                        logger.info(f"⏸️ 𝐀𝐮𝐭𝐨-𝐫𝐞𝐬𝐭𝐚𝐫𝐭 𝐝𝐢𝐬𝐚𝐛𝐥𝐞𝐝 𝐟𝐨𝐫 𝐮𝐬𝐞𝐫 {user_id}")
                        continue

                    user_folder = os.path.join(UPLOAD_BOTS_DIR, str(user_id))
                    file_ext = os.path.splitext(file_name)[1].lower()

                    if file_ext == ".py":
                        threading.Thread(
                            target=self._restart_py_script,
                            args=(user_id, file_path, user_folder, file_name),
                        ).start()
                    elif file_ext == ".js":
                        threading.Thread(
                            target=self._restart_js_script,
                            args=(user_id, file_path, user_folder, file_name),
                        ).start()

                    recovered.append({"user_id": user_id, "file_name": file_name, "status": "recovering"})
                    logger.info(f"🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {user_id}/{file_name}")
                    time.sleep(1)
                except Exception as e:
                    logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐫𝐞𝐜𝐨𝐯𝐞𝐫𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭 {script}: {e}")

            return recovered
        except Exception as e:
            logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐢𝐧 𝐫𝐞𝐜𝐨𝐯𝐞𝐫𝐲 𝐬𝐲𝐬𝐭𝐞𝐦: {e}")
            return []

    def _restart_py_script(self, user_id: int, file_path: str, user_folder: str, file_name: str):
        try:
            script_key = f"{user_id}_{file_name}"
            if script_key in bot_scripts:
                return

            log_file_path = os.path.join(user_folder, f"{os.path.splitext(file_name)[0]}.log")
            log_file = open(log_file_path, "a", encoding="utf-8", errors="ignore")

            process = subprocess.Popen(
                [sys.executable, file_path],
                cwd=user_folder,
                stdout=log_file,
                stderr=log_file,
                stdin=subprocess.PIPE,
                encoding="utf-8",
                errors="ignore",
            )

            bot_scripts[script_key] = {
                "process": process,
                "log_file": log_file,
                "file_name": file_name,
                "user_id": user_id,
                "start_time": datetime.now(),
                "type": "py",
                "script_key": script_key,
            }
            self.save_running_script(user_id, file_name, file_path, process.pid)
        except Exception as e:
            logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐫𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠 𝐏𝐲𝐭𝐡𝐨𝐧 𝐬𝐜𝐫𝐢𝐩𝐭 {file_name}: {e}")

    def _restart_js_script(self, user_id: int, file_path: str, user_folder: str, file_name: str):
        try:
            script_key = f"{user_id}_{file_name}"
            if script_key in bot_scripts:
                return

            log_file_path = os.path.join(user_folder, f"{os.path.splitext(file_name)[0]}.log")
            log_file = open(log_file_path, "a", encoding="utf-8", errors="ignore")

            process = subprocess.Popen(
                ["node", file_path],
                cwd=user_folder,
                stdout=log_file,
                stderr=log_file,
                stdin=subprocess.PIPE,
                encoding="utf-8",
                errors="ignore",
            )

            bot_scripts[script_key] = {
                "process": process,
                "log_file": log_file,
                "file_name": file_name,
                "user_id": user_id,
                "start_time": datetime.now(),
                "type": "js",
                "script_key": script_key,
            }
            self.save_running_script(user_id, file_name, file_path, process.pid)
        except Exception as e:
            logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐫𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠 𝐉𝐒 𝐬𝐜𝐫𝐢𝐩𝐭 {file_name}: {e}")

    def get_running_count(self):
        try:
            if os.path.exists(self.running_scripts_file):
                with open(self.running_scripts_file, "r") as f:
                    data = json.load(f)
                return len(data.get("running_scripts", []))
            return 0
        except Exception:
            return 0


recovery_system = AutoRecoverySystem()

# ================================
# 𝐃𝐀𝐓𝐀𝐁𝐀𝐒𝐄 𝐒𝐄𝐓𝐔𝐏
# ================================
def init_db():
    try:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS subscriptions (user_id INTEGER PRIMARY KEY, expiry TEXT, tier TEXT, created_at TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS user_files (user_id INTEGER, file_name TEXT, file_type TEXT, uploaded_at TEXT, PRIMARY KEY (user_id, file_name))")
        c.execute("CREATE TABLE IF NOT EXISTS active_users (user_id INTEGER PRIMARY KEY, username TEXT, first_join TEXT, last_seen TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS admins (user_id INTEGER PRIMARY KEY, added_by INTEGER, added_at TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS user_stats (user_id INTEGER PRIMARY KEY, uploads_count INTEGER, scripts_run INTEGER, total_upload_size INTEGER)")
        c.execute("INSERT OR IGNORE INTO admins (user_id, added_by, added_at) VALUES (?, ?, ?)", (OWNER_ID, OWNER_ID, datetime.now().isoformat()))
        if ADMIN_ID != OWNER_ID:
            c.execute("INSERT OR IGNORE INTO admins (user_id, added_by, added_at) VALUES (?, ?, ?)", (ADMIN_ID, OWNER_ID, datetime.now().isoformat()))
        conn.commit()
        conn.close()
    except Exception as e:
        logger.error(f"❌ 𝐃𝐚𝐭𝐚𝐛𝐚𝐬𝐞 𝐢𝐧𝐢𝐭𝐢𝐚𝐥𝐢𝐳𝐚𝐭𝐢𝐨𝐧 𝐞𝐫𝐫𝐨𝐫: {e}", exc_info=True)


def load_data():
    try:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        c.execute("SELECT user_id, expiry, tier FROM subscriptions")
        for user_id, expiry, tier in c.fetchall():
            try:
                user_subscriptions[user_id] = {
                    "expiry": datetime.fromisoformat(expiry) if expiry else None,
                    "tier": tier or "free",
                }
            except Exception:
                pass
        c.execute("SELECT user_id, file_name, file_type FROM user_files")
        for user_id, file_name, file_type in c.fetchall():
            user_files.setdefault(user_id, []).append((file_name, file_type))
        c.execute("SELECT user_id FROM active_users")
        active_users.update(uid for (uid,) in c.fetchall())
        c.execute("SELECT user_id FROM admins")
        admin_ids.update(uid for (uid,) in c.fetchall())
        conn.close()
    except Exception as e:
        logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐥𝐨𝐚𝐝𝐢𝐧𝐠 𝐝𝐚𝐭𝐚: {e}", exc_info=True)


init_db()
load_data()

# ================================
# 𝐇𝐄𝐋𝐏𝐄𝐑 𝐅𝐔𝐍𝐂𝐓𝐈𝐎𝐍𝐒
# ================================
def sanitize_filename(file_name):
    file_name = os.path.basename(str(file_name)).replace("\x00", "")
    file_name = re.sub(r"[^A-Za-z0-9._ -]", "_", file_name)
    if file_name in {"", ".", ".."}:
        return None
    return file_name


def sanitize_relative_path(file_name):
    raw = str(file_name).replace("\x00", "").replace("\\", "/")
    if not raw or raw.startswith("/"):
        return None
    parts = []
    for part in raw.split("/"):
        if part in {"", "."}:
            continue
        if part == "..":
            return None
        clean = re.sub(r"[^A-Za-z0-9._ -]", "_", part)
        if clean in {"", ".", ".."}:
            return None
        parts.append(clean)
    return os.path.join(*parts) if parts else None


def safe_user_file_path(user_id, file_name):
    clean_name = sanitize_relative_path(file_name)
    if not clean_name:
        return None
    user_folder = os.path.realpath(get_user_folder(user_id))
    candidate = os.path.realpath(os.path.join(user_folder, clean_name))
    if os.path.commonpath([user_folder, candidate]) != user_folder:
        return None
    return candidate


def safe_extract_zip(zip_ref, destination):
    destination = os.path.realpath(destination)
    for member in zip_ref.infolist():
        target = os.path.realpath(os.path.join(destination, member.filename))
        if os.path.commonpath([destination, target]) != destination:
            raise ValueError("Unsafe ZIP path detected")
    zip_ref.extractall(destination)


def get_user_folder(user_id):
    user_folder = os.path.join(UPLOAD_BOTS_DIR, str(user_id))
    os.makedirs(user_folder, exist_ok=True)
    return user_folder


def get_user_tier(user_id):
    if user_id == OWNER_ID or user_id in admin_ids:
        return "owner"
    if user_id in user_subscriptions:
        sub = user_subscriptions[user_id]
        if sub.get("expiry") and sub["expiry"] > datetime.now():
            return sub.get("tier", "premium")
    return "free"


def get_user_file_limit(user_id):
    return TIER_SYSTEM[get_user_tier(user_id)]["upload_limit"]


def get_user_file_count(user_id):
    return len(user_files.get(user_id, []))


def is_bot_running(user_id, file_name):
    script_key = f"{user_id}_{file_name}"
    script_info = bot_scripts.get(script_key)
    if script_info and script_info.get("process"):
        try:
            proc = psutil.Process(script_info["process"].pid)
            return proc.is_running() and proc.status() != psutil.STATUS_ZOMBIE
        except psutil.NoSuchProcess:
            recovery_system.remove_running_script(user_id, file_name)
            bot_scripts.pop(script_key, None)
            return False
    return False


def kill_process_tree(process_info):
    try:
        process = process_info.get("process")
        if process and hasattr(process, "pid"):
            try:
                parent = psutil.Process(process.pid)
                for child in parent.children(recursive=True):
                    try:
                        child.terminate()
                    except Exception:
                        pass
                try:
                    parent.terminate()
                    parent.wait(timeout=3)
                except Exception:
                    try:
                        parent.kill()
                    except Exception:
                        pass
                if "user_id" in process_info and "file_name" in process_info:
                    recovery_system.remove_running_script(process_info["user_id"], process_info["file_name"])
            except psutil.NoSuchProcess:
                pass
    except Exception as e:
        logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐤𝐢𝐥𝐥𝐢𝐧𝐠 𝐩𝐫𝐨𝐜𝐞𝐬𝐬: {e}")


def send_restart_notification():
    notification_text = B("""
🚨 *𝐈𝐌𝐏𝐎𝐑𝐓𝐀𝐍𝐓 𝐀𝐍𝐍𝐎𝐔𝐍𝐂𝐄𝐌𝐄𝐍𝐓*

𝐁𝐨𝐭 𝐢𝐬 𝐫𝐞𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠 𝐟𝐨𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞.
""")
    for user_id in list(active_users):
        try:
            bot.send_message(user_id, notification_text, parse_mode="Markdown")
        except Exception:
            pass
        time.sleep(0.1)


# ================================
# 𝐁𝐔𝐓𝐓𝐎𝐍 𝐋𝐀𝐘𝐎𝐔𝐓𝐒
# ================================
def create_main_menu_inline(user_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    user_buttons = [
        types.InlineKeyboardButton(B("📤 𝐔𝐩𝐥𝐨𝐚𝐝"), callback_data="upload"),
        types.InlineKeyboardButton(B("📂 𝐌𝐲 𝐅𝐢𝐥𝐞𝐬"), callback_data="check_files"),
        types.InlineKeyboardButton(B("⚡ 𝐒𝐩𝐞𝐞𝐝"), callback_data="speed"),
        types.InlineKeyboardButton(B("📊 𝐒𝐭𝐚𝐭𝐬"), callback_data="stats"),
        types.InlineKeyboardButton(B("👤 𝐏𝐫𝐨𝐟𝐢𝐥𝐞"), callback_data="profile"),
        types.InlineKeyboardButton(B("📦 𝐌𝐨𝐝𝐮𝐥𝐞"), callback_data="module_menu"),
        types.InlineKeyboardButton(B("🔄 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐀𝐥𝐥"), callback_data="restart_all"),
    ]
    if user_id in admin_ids:
        admin_buttons = [
            types.InlineKeyboardButton(B("👑 𝐀𝐝𝐦𝐢𝐧"), callback_data="admin_panel"),
            types.InlineKeyboardButton(B("💳 𝐒𝐮𝐛𝐬"), callback_data="subscription"),
            types.InlineKeyboardButton(B("📢 𝐁𝐫𝐨𝐚𝐝𝐜𝐚𝐬𝐭"), callback_data="broadcast"),
            types.InlineKeyboardButton(
                B("🔒 𝐋𝐨𝐜𝐤") if not bot_locked else B("🔓 𝐔𝐧𝐥𝐨𝐜𝐤"),
                callback_data="lock_bot" if not bot_locked else "unlock_bot",
            ),
            types.InlineKeyboardButton(B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫"), callback_data="recover_all"),
            types.InlineKeyboardButton(B("📈 𝐀𝐧𝐚𝐥𝐲𝐭𝐢𝐜𝐬"), callback_data="analytics"),
            types.InlineKeyboardButton(B("🚀 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐁𝐨𝐭"), callback_data="restart_bot"),
        ]
        markup.add(user_buttons[0], user_buttons[1])
        markup.add(user_buttons[2], admin_buttons[0])
        markup.add(admin_buttons[1], admin_buttons[2])
        markup.add(admin_buttons[3], admin_buttons[4])
        markup.add(user_buttons[5], admin_buttons[6])
        markup.add(admin_buttons[5], user_buttons[6])
        markup.add(user_buttons[3], user_buttons[4])
    else:
        markup.add(user_buttons[0], user_buttons[1])
        markup.add(user_buttons[2], user_buttons[3])
        markup.add(user_buttons[4], user_buttons[5])
        markup.add(user_buttons[6])
    return markup


def create_reply_keyboard_main_menu(user_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    if user_id in admin_ids:
        buttons = [
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝"), B("📂 𝐌𝐲 𝐅𝐢𝐥𝐞𝐬"),
            B("⚡ 𝐒𝐩𝐞𝐞𝐝"), B("📊 𝐒𝐭𝐚𝐭𝐬"),
            B("👤 𝐏𝐫𝐨𝐟𝐢𝐥𝐞"), B("📦 𝐌𝐨𝐝𝐮𝐥𝐞"),
            B("👑 𝐀𝐝𝐦𝐢𝐧"), B("💳 𝐒𝐮𝐛𝐬"),
            B("📢 𝐁𝐫𝐨𝐚𝐝𝐜𝐚𝐬𝐭"), B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫"),
            B("🔄 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐀𝐥𝐥"), B("🚀 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐁𝐨𝐭"),
        ]
    else:
        buttons = [
            B("📤 𝐔𝐩𝐥𝐨𝐚𝐝"), B("📂 𝐌𝐲 𝐅𝐢𝐥𝐞𝐬"),
            B("⚡ 𝐒𝐩𝐞𝐞𝐝"), B("📊 𝐒𝐭𝐚𝐭𝐬"),
            B("👤 𝐏𝐫𝐨𝐟𝐢𝐥𝐞"), B("📦 𝐌𝐨𝐝𝐮𝐥𝐞"),
            B("🔄 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐀𝐥𝐥"),
        ]
    for i in range(0, len(buttons), 2):
        markup.add(*[types.KeyboardButton(text) for text in buttons[i : i + 2]])
    return markup


def create_control_buttons(user_id, file_name, is_running=True):
    markup = types.InlineKeyboardMarkup(row_width=2)
    if is_running:
        markup.row(
            types.InlineKeyboardButton(B("🔴 𝐒𝐭𝐨𝐩"), callback_data=f"stop_{user_id}_{file_name}"),
            types.InlineKeyboardButton(B("🔄 𝐑𝐞𝐬𝐭𝐚𝐫𝐭"), callback_data=f"restart_{user_id}_{file_name}"),
        )
        markup.row(
            types.InlineKeyboardButton(B("🗑️ 𝐃𝐞𝐥𝐞𝐭𝐞"), callback_data=f"delete_{user_id}_{file_name}"),
            types.InlineKeyboardButton(B("📜 𝐋𝐨𝐠𝐬"), callback_data=f"logs_{user_id}_{file_name}"),
        )
    else:
        markup.row(
            types.InlineKeyboardButton(B("🟢 𝐒𝐭𝐚𝐫𝐭"), callback_data=f"start_{user_id}_{file_name}"),
            types.InlineKeyboardButton(B("🗑️ 𝐃𝐞𝐥𝐞𝐭𝐞"), callback_data=f"delete_{user_id}_{file_name}"),
        )
        markup.row(types.InlineKeyboardButton(B("📜 𝐕𝐢𝐞𝐰 𝐋𝐨𝐠𝐬"), callback_data=f"logs_{user_id}_{file_name}"))
    markup.add(types.InlineKeyboardButton(B("🔙 𝐁𝐚𝐜𝐤"), callback_data="check_files"))
    return markup


def create_admin_panel():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.row(
        types.InlineKeyboardButton(B("➕ 𝐀𝐝𝐝 𝐀𝐝𝐦𝐢𝐧"), callback_data="add_admin"),
        types.InlineKeyboardButton(B("➖ 𝐑𝐞𝐦𝐨𝐯𝐞 𝐀𝐝𝐦𝐢𝐧"), callback_data="remove_admin"),
    )
    markup.row(
        types.InlineKeyboardButton(B("📋 𝐋𝐢𝐬𝐭 𝐀𝐝𝐦𝐢𝐧𝐬"), callback_data="list_admins"),
        types.InlineKeyboardButton(B("📊 𝐒𝐲𝐬𝐭𝐞𝐦 𝐒𝐭𝐚𝐭𝐬"), callback_data="system_stats"),
    )
    markup.add(types.InlineKeyboardButton(B("🔙 𝐁𝐚𝐜𝐤"), callback_data="back_to_main"))
    return markup


def create_subscription_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.row(
        types.InlineKeyboardButton(B("➕ 𝐀𝐝𝐝 𝐒𝐮𝐛"), callback_data="add_subscription"),
        types.InlineKeyboardButton(B("➖ 𝐑𝐞𝐦𝐨𝐯𝐞 𝐒𝐮𝐛"), callback_data="remove_subscription"),
    )
    markup.row(types.InlineKeyboardButton(B("🔍 𝐂𝐡𝐞𝐜𝐤 𝐒𝐮𝐛"), callback_data="check_subscription"))
    markup.row(types.InlineKeyboardButton(B("🔙 𝐁𝐚𝐜𝐤"), callback_data="back_to_main"))
    return markup


# ================================
# 𝐒𝐂𝐑𝐈𝐏𝐓 𝐑𝐔𝐍𝐍𝐈𝐍𝐆 & 𝐌𝐎𝐃𝐔𝐋𝐄 𝐌𝐀𝐍𝐀𝐆𝐄𝐑
# ================================
TELEGRAM_MODULES = {
    "telebot": "pyTelegramBotAPI",
    "telegram": "python-telegram-bot",
    "aiogram": "aiogram",
    "pyrogram": "pyrogram",
    "telethon": "telethon",
    "requests": "requests",
    "flask": "Flask",
    "psutil": "psutil",
    "qrcode": "qrcode",
    "pillow": "Pillow",
    "pil": "Pillow",
    "cryptography": "cryptography",
    "bs4": "beautifulsoup4",
    "pandas": "pandas",
    "numpy": "numpy",
    "aiohttp": "aiohttp",
    "dotenv": "python-dotenv",
    "pymongo": "pymongo",
    "fitz": "pymupdf",
    "phonenumbers": "phonenumbers",
    "ddddocr": "ddddocr",
}

LOCAL_PROJECT_MODULES = {
    "aadhaar_engine",
    "database",
    "stats_manager",
    "pdf_processor",
    "uidai_http",
    "firebase_batch",
}


def _is_local_module(mod_name: str, script_dir: str) -> bool:
    if mod_name in LOCAL_PROJECT_MODULES:
        return True
    for folder in [d for d in (script_dir, BASE_DIR) if d and os.path.isdir(d)]:
        if os.path.isfile(os.path.join(folder, f"{mod_name}.py")) or os.path.isdir(os.path.join(folder, mod_name)):
            return True
    return False


def scan_required_modules(file_path):
    required = []
    script_dir = os.path.dirname(os.path.abspath(file_path))
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        imports = set(re.findall(r"^\s*import\s+([a-zA-Z0-9_\.]+)", content, re.MULTILINE))
        imports |= set(re.findall(r"^\s*from\s+([a-zA-Z0-9_\.]+)\s+import", content, re.MULTILINE))
        top_level = sorted(set(i.split(".")[0] for i in imports))
        stdlib = set(getattr(sys, "stdlib_module_names", []))
        seen = set()
        for mod in top_level:
            if mod in stdlib or mod in seen or _is_local_module(mod, script_dir):
                continue
            seen.add(mod)
            try:
                __import__(mod)
            except ImportError:
                required.append((mod, TELEGRAM_MODULES.get(mod.lower(), mod)))
    except Exception as e:
        logger.error(f"❌ 𝐌𝐨𝐝𝐮𝐥𝐞 𝐬𝐜𝐚𝐧 𝐞𝐫𝐫𝐨𝐫: {e}")
    return required


def install_requirements_file(req_path: str, chat_id: int):
    if not req_path or not os.path.isfile(req_path):
        return
    bot.send_message(chat_id, B("📦 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐢𝐧𝐠 𝐟𝐫𝐨𝐦 𝐫𝐞𝐪𝐮𝐢𝐫𝐞𝐦𝐞𝐧𝐭𝐬.𝐭𝐱𝐭..."))
    proc = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", req_path],
        cwd=os.path.dirname(req_path),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        err_tail = (proc.stderr or proc.stdout or "pip install failed")[-800:]
        logger.error(f"❌ 𝐫𝐞𝐪𝐮𝐢𝐫𝐞𝐦𝐞𝐧𝐭𝐬.𝐭𝐱𝐭 𝐟𝐚𝐢𝐥𝐞𝐝: {err_tail}")
        bot.send_message(chat_id, B(f"⚠️ 𝐏𝐢𝐩 𝐰𝐚𝐫𝐧𝐢𝐧𝐠:\n{err_tail}"))


def attempt_install_pip(module_name, message):
    package_name = TELEGRAM_MODULES.get(module_name.lower(), module_name)
    if package_name is None:
        return False
    try:
        bot.reply_to(message, B(f"🐍 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐢𝐧𝐠 `{module_name}`..."))
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package_name],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            bot.reply_to(message, B(f"✅ 𝐏𝐚𝐜𝐤𝐚𝐠𝐞 `{package_name}` 𝐢𝐧𝐬𝐭𝐚𝐥𝐥𝐞𝐝."))
            return True
        err_tail = (result.stderr or result.stdout or "install failed")[-500:]
        bot.reply_to(message, B(f"❌ 𝐅𝐚𝐢𝐥𝐞𝐝 𝐭𝐨 𝐢𝐧𝐬𝐭𝐚𝐥𝐥 `{package_name}`:\n{err_tail}"))
        return False
    except Exception as e:
        bot.reply_to(message, B(f"❌ 𝐄𝐫𝐫𝐨𝐫: {str(e)}"))
        return False


pending_module_installs = {}


def create_module_install_markup(req_id, modules):
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton(B("📥 𝐈𝐧𝐬𝐭𝐚𝐥𝐥 𝐀𝐥𝐥"), callback_data=f"instmod_all_{req_id}"))
    return markup


def render_module_list_text(modules):
    lines = [B("📦 𝐑𝐄𝐐𝐔𝐈𝐑𝐄𝐃 𝐌𝐎𝐃𝐔𝐋𝐄𝐒") + "\n"]
    for _, pip_name, installed in modules:
        lines.append(f"{'✅' if installed else '⬜'} `{pip_name}`")
    lines.append("\n" + B("𝐓𝐚𝐩 𝐈𝐧𝐬𝐭𝐚𝐥𝐥 𝐀𝐥𝐥 𝐭𝐨 𝐢𝐧𝐬𝐭𝐚𝐥𝐥 𝐭𝐡𝐞𝐦 𝐨𝐧 𝐭𝐡𝐞 𝐬𝐞𝐫𝐯𝐞𝐫."))
    return "\n".join(lines)


def show_required_modules(message, user_id, file_path):
    try:
        required = scan_required_modules(file_path)
        if not required:
            return
        req_id = f"{int(time.time())}{random.randint(100, 999)}"
        modules = [[mod, pip_name, False] for mod, pip_name in required]
        pending_module_installs[req_id] = {"user_id": user_id, "modules": modules}
        bot.send_message(
            message.chat.id,
            render_module_list_text(modules),
            reply_markup=create_module_install_markup(req_id, modules),
            parse_mode="Markdown",
        )
    except Exception as e:
        logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐬𝐡𝐨𝐰𝐢𝐧𝐠 𝐦𝐨𝐝𝐮𝐥𝐞𝐬: {e}")


def install_all_modules_callback(call):
    try:
        req_id = call.data.split("instmod_all_", 1)[1]
        entry = pending_module_installs.get(req_id)
        if not entry:
            bot.answer_callback_query(call.id, B("❌ 𝐄𝐱𝐩𝐢𝐫𝐞𝐝 𝐨𝐫 𝐧𝐨𝐭 𝐟𝐨𝐮𝐧𝐝"), show_alert=True)
            return
        if call.from_user.id not in admin_ids:
            bot.answer_callback_query(call.id, B("⚠️ 𝐏𝐞𝐫𝐦𝐢𝐬𝐬𝐢𝐨𝐧 𝐝𝐞𝐧𝐢𝐞𝐝"), show_alert=True)
            return

        bot.answer_callback_query(call.id, B("📥 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐢𝐧𝐠..."))
        modules = entry["modules"]
        for i, (_, pip_name, installed) in enumerate(modules):
            if installed:
                continue
            try:
                result = subprocess.run([sys.executable, "-m", "pip", "install", pip_name], capture_output=True, text=True, check=False)
                modules[i][2] = result.returncode == 0
            except Exception:
                modules[i][2] = False
            try:
                bot.edit_message_text(
                    render_module_list_text(modules),
                    call.message.chat.id,
                    call.message.message_id,
                    reply_markup=create_module_install_markup(req_id, modules) if any(not m[2] for m in modules) else None,
                    parse_mode="Markdown",
                )
            except Exception:
                pass
        if all(m[2] for m in modules):
            pending_module_installs.pop(req_id, None)
    except Exception as e:
        logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐢𝐧𝐬𝐭𝐚𝐥𝐥𝐢𝐧𝐠 𝐦𝐨𝐝𝐮𝐥𝐞𝐬: {e}")


def command_module(message):
    msg = bot.reply_to(message, B("📦 𝐒𝐞𝐧𝐝 𝐦𝐞 𝐚𝐧𝐲 𝐭𝐞𝐱𝐭 𝐚𝐧𝐝 𝐈'𝐥𝐥 𝐭𝐮𝐫𝐧 𝐢𝐭 𝐢𝐧𝐭𝐨 𝐚 𝐝𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐚𝐛𝐥𝐞 𝐦𝐨𝐝𝐮𝐥𝐞 𝐟𝐢𝐥𝐞."))
    bot.register_next_step_handler(msg, process_module_text)


def module_menu_callback(call):
    bot.answer_callback_query(call.id)
    msg = bot.send_message(call.message.chat.id, B("📦 𝐒𝐞𝐧𝐝 𝐦𝐞 𝐚𝐧𝐲 𝐭𝐞𝐱𝐭 𝐚𝐧𝐝 𝐈'𝐥𝐥 𝐭𝐮𝐫𝐧 𝐢𝐭 𝐢𝐧𝐭𝐨 𝐚 𝐝𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐚𝐛𝐥𝐞 𝐦𝐨𝐝𝐮𝐥𝐞 𝐟𝐢𝐥𝐞."))
    bot.register_next_step_handler(msg, process_module_text)


def process_module_text(message):
    if not message.text:
        bot.reply_to(message, B("⚠️ 𝐏𝐥𝐞𝐚𝐬𝐞 𝐬𝐞𝐧𝐝 𝐭𝐞𝐱𝐭 𝐨𝐧𝐥𝐲."))
        return
    try:
        filepath = os.path.join(tempfile.gettempdir(), f"module_{int(time.time())}.txt")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(B(message.text))
        with open(filepath, "rb") as f:
            bot.send_document(message.chat.id, f, caption=B("✅ 𝐘𝐨𝐮𝐫 𝐦𝐨𝐝𝐮𝐥𝐞 𝐢𝐬 𝐫𝐞𝐚𝐝𝐲!"))
        os.remove(filepath)
    except Exception as e:
        bot.reply_to(message, B(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐜𝐫𝐞𝐚𝐭𝐢𝐧𝐠 𝐦𝐨𝐝𝐮𝐥𝐞: {str(e)}"))


def run_script(script_path, user_id, user_folder, file_name, message):
    try:
        msg = bot.reply_to(message, ProgressAnimation.execute_animation()[0])
        for frame in ProgressAnimation.execute_animation():
            try:
                bot.edit_message_text(frame, message.chat.id, msg.message_id)
                time.sleep(0.3)
            except Exception:
                pass

        if not os.path.exists(script_path):
            bot.edit_message_text(B(f"❌ 𝐅𝐢𝐥𝐞 𝐧𝐨𝐭 𝐟𝐨𝐮𝐧𝐝: `{file_name}`"), message.chat.id, msg.message_id)
            return

        for module_name, package_name in scan_required_modules(script_path):
            if not attempt_install_pip(module_name, message):
                bot.edit_message_text(
                    B(f"❌ 𝐑𝐞𝐪𝐮𝐢𝐫𝐞𝐝 𝐦𝐨𝐝𝐮𝐥𝐞 `{package_name}` 𝐜𝐨𝐮𝐥𝐝 𝐧𝐨𝐭 𝐛𝐞 𝐢𝐧𝐬𝐭𝐚𝐥𝐥𝐞𝐝."),
                    message.chat.id,
                    msg.message_id,
                )
                return

        check_proc = subprocess.Popen(
            [sys.executable, "-m", "py_compile", script_path],
            cwd=user_folder,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        stdout, stderr = check_proc.communicate(timeout=5)
        if check_proc.returncode != 0:
            error_text = (stderr or stdout or "Syntax check failed")[-1000:]
            bot.edit_message_text(B(f"❌ 𝐏𝐲𝐭𝐡𝐨𝐧 𝐬𝐲𝐧𝐭𝐚𝐱 𝐞𝐫𝐫𝐨𝐫:\\n{error_text}"), message.chat.id, msg.message_id)
            return

        log_file_path = os.path.join(user_folder, f"{os.path.splitext(file_name)[0]}.log")
        log_file = open(log_file_path, "w", encoding="utf-8", errors="ignore")

        process = subprocess.Popen(
            [sys.executable, script_path],
            cwd=user_folder,
            stdout=log_file,
            stderr=log_file,
            stdin=subprocess.PIPE,
            encoding="utf-8",
            errors="ignore",
        )

        script_key = f"{user_id}_{file_name}"
        bot_scripts[script_key] = {
            "process": process,
            "log_file": log_file,
            "file_name": file_name,
            "user_id": user_id,
            "start_time": datetime.now(),
            "type": "py",
            "script_key": script_key,
        }
        recovery_system.save_running_script(user_id, file_name, script_path, process.pid)

        bot.edit_message_text(
            B(f"✅ 𝐏𝐲𝐭𝐡𝐨𝐧 𝐬𝐜𝐫𝐢𝐩𝐭 `{file_name}` 𝐬𝐭𝐚𝐫𝐭𝐞𝐝!\n📊 𝐏𝐈𝐃: `{process.pid}`"),
            message.chat.id,
            msg.message_id,
        )
    except Exception as e:
        bot.reply_to(message, B(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠 𝐬𝐜𝐫𝐢𝐩𝐭: {str(e)}"))


def run_js_script(script_path, user_id, user_folder, file_name, message):
    try:
        msg = bot.reply_to(message, ProgressAnimation.execute_animation()[0])
        for frame in ProgressAnimation.execute_animation():
            try:
                bot.edit_message_text(frame, message.chat.id, msg.message_id)
                time.sleep(0.3)
            except Exception:
                pass

        if not os.path.exists(script_path):
            bot.edit_message_text(B(f"❌ 𝐅𝐢𝐥𝐞 𝐧𝐨𝐭 𝐟𝐨𝐮𝐧𝐝: `{file_name}`"), message.chat.id, msg.message_id)
            return

        log_file_path = os.path.join(user_folder, f"{os.path.splitext(file_name)[0]}.log")
        log_file = open(log_file_path, "w", encoding="utf-8", errors="ignore")

        process = subprocess.Popen(
            ["node", script_path],
            cwd=user_folder,
            stdout=log_file,
            stderr=log_file,
            stdin=subprocess.PIPE,
            encoding="utf-8",
            errors="ignore",
        )

        script_key = f"{user_id}_{file_name}"
        bot_scripts[script_key] = {
            "process": process,
            "log_file": log_file,
            "file_name": file_name,
            "user_id": user_id,
            "start_time": datetime.now(),
            "type": "js",
            "script_key": script_key,
        }
        recovery_system.save_running_script(user_id, file_name, script_path, process.pid)

        bot.edit_message_text(
            B(f"✅ 𝐉𝐒 𝐬𝐜𝐫𝐢𝐩𝐭 `{file_name}` 𝐬𝐭𝐚𝐫𝐭𝐞𝐝!\n📊 𝐏𝐈𝐃: `{process.pid}`"),
            message.chat.id,
            msg.message_id,
        )
    except Exception as e:
        bot.reply_to(message, B(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐬𝐭𝐚𝐫𝐭𝐢𝐧𝐠 𝐉𝐒 𝐬𝐜𝐫𝐢𝐩𝐭: {str(e)}"))


# ================================
# 𝐃𝐀𝐓𝐀𝐁𝐀𝐒𝐄 𝐎𝐏𝐄𝐑𝐀𝐓𝐈𝐎𝐍𝐒
# ================================
DB_LOCK = threading.Lock()


def save_user_file(user_id, file_name, file_type="py"):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute(
                "INSERT OR REPLACE INTO user_files (user_id, file_name, file_type, uploaded_at) VALUES (?, ?, ?, ?)",
                (user_id, file_name, file_type, datetime.now().isoformat()),
            )
            conn.commit()
            lst = [f for f in user_files.get(user_id, []) if f[0] != file_name]
            lst.append((file_name, file_type))
            user_files[user_id] = lst
        finally:
            conn.close()


def remove_user_file_db(user_id, file_name):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute("DELETE FROM user_files WHERE user_id = ? AND file_name = ?", (user_id, file_name))
            conn.commit()
            if user_id in user_files:
                user_files[user_id] = [f for f in user_files[user_id] if f[0] != file_name]
                if not user_files[user_id]:
                    del user_files[user_id]
            recovery_system.remove_running_script(user_id, file_name)
        finally:
            conn.close()


def add_active_user(user_id, username=None):
    active_users.add(user_id)
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute(
                "INSERT OR REPLACE INTO active_users (user_id, username, first_join, last_seen) VALUES (?, ?, COALESCE((SELECT first_join FROM active_users WHERE user_id = ?), ?), ?)",
                (user_id, username, user_id, datetime.now().isoformat(), datetime.now().isoformat()),
            )
            conn.commit()
        finally:
            conn.close()


def save_subscription(user_id, expiry, tier="premium"):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute(
                "INSERT OR REPLACE INTO subscriptions (user_id, expiry, tier, created_at) VALUES (?, ?, ?, ?)",
                (user_id, expiry.isoformat() if expiry else None, tier, datetime.now().isoformat()),
            )
            conn.commit()
            user_subscriptions[user_id] = {"expiry": expiry, "tier": tier}
        finally:
            conn.close()


def remove_subscription_db(user_id):
    with DB_LOCK:
        conn = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
        c = conn.cursor()
        try:
            c.execute("DELETE FROM subscriptions WHERE user_id = ?", (user_id,))
            conn.commit()
            user_subscriptions.pop(user_id, None)
        finally:
            conn.close()


# ================================
# 𝐂𝐎𝐌𝐌𝐀𝐍𝐃 & 𝐔𝐏𝐋𝐎𝐀𝐃 𝐇𝐀𝐍𝐃𝐋𝐄𝐑𝐒
# ================================
@bot.message_handler(commands=["start"])
def command_send_welcome(message):
    user_id = message.from_user.id
    add_active_user(user_id, message.from_user.username)
    tier = get_user_tier(user_id)
    tier_info = TIER_SYSTEM[tier]
    welcome_text = B(f"""
┏━━━━━━━━━━━━━━━━━━━━━━┓
┃   🚀 𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐁𝐎𝐓   ┃
┃      𝐕𝐄𝐑𝐒𝐈𝐎𝐍 𝟑.𝟏     ┃
┗━━━━━━━━━━━━━━━━━━━━━━┛

⚡ 𝐀𝐚 𝐠𝐚𝐲𝐚 𝐛𝐡𝐚𝐢, {message.from_user.first_name}! 🔥
🆔 𝐈𝐃: `{user_id}`
🎫 𝐓𝐢𝐞𝐫: {tier_info['icon']} {tier_info['name']}
📁 𝐅𝐢𝐥𝐞𝐬: {get_user_file_count(user_id)}/{get_user_file_limit(user_id)}
""")
    bot.send_message(message.chat.id, welcome_text, reply_markup=create_reply_keyboard_main_menu(user_id), parse_mode="Markdown")


@bot.message_handler(commands=["module"])
def module_command_entry(message):
    command_module(message)


@bot.message_handler(commands=["help"])
def command_help(message):
    bot.reply_to(message, B("🤖 *𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐁𝐎𝐓 𝐇𝐄𝐋𝐏*\n/start /help /module /stats"), parse_mode="Markdown")


@bot.message_handler(commands=["recover"])
def command_recover_scripts(message):
    if message.from_user.id not in admin_ids:
        return
    recovered = recovery_system.recover_all_scripts()
    bot.reply_to(message, B(f"🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫𝐞𝐝: {len(recovered)} 𝐬𝐜𝐫𝐢𝐩𝐭𝐬"))


@bot.message_handler(commands=["stats"])
def command_stats(message):
    running_scripts = len([k for k, v in bot_scripts.items() if is_bot_running(v["user_id"], v["file_name"])])
    bot.reply_to(message, B(f"📊 𝐔𝐬𝐞𝐫𝐬: {len(active_users)} | 𝐑𝐮𝐧𝐧𝐢𝐧𝐠: {running_scripts}"))


@bot.message_handler(commands=["restartall"])
def command_restart_all(message):
    if message.from_user.id not in admin_ids:
        return
    restarted = 0
    for uid, files in user_files.items():
        for file_name, file_type in files:
            user_folder = get_user_folder(uid)
            file_path = safe_user_file_path(uid, file_name)
            if file_path and os.path.exists(file_path):
                if file_type == "py":
                    threading.Thread(target=run_script, args=(file_path, uid, user_folder, file_name, message)).start()
                elif file_type == "js":
                    threading.Thread(target=run_js_script, args=(file_path, uid, user_folder, file_name, message)).start()
                restarted += 1
    bot.reply_to(message, B(f"✅ 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐞𝐝 {restarted} 𝐬𝐜𝐫𝐢𝐩𝐭𝐬."))


@bot.message_handler(commands=["restartbot"])
def command_restart_bot(message):
    if message.from_user.id not in admin_ids:
        return
    cleanup()
    os.execv(sys.executable, [sys.executable] + sys.argv)


def send_file_panel_after_upload(chat_id, user_id, file_name, delay=1.5):
    try:
        time.sleep(delay)
        is_running = is_bot_running(user_id, file_name)
        bot.send_message(
            chat_id,
            B(f"⚙️ 𝐂𝐨𝐧𝐭𝐫𝐨𝐥𝐬 𝐟𝐨𝐫: `{file_name}`\n📊 𝐒𝐭𝐚𝐭𝐮𝐬: {'🟢 𝐑𝐮𝐧𝐧𝐢𝐧𝐠' if is_running else '🔴 𝐒𝐭𝐨𝐩𝐩𝐞𝐝'}"),
            reply_markup=create_control_buttons(user_id, file_name, is_running),
            parse_mode="Markdown",
        )
    except Exception as e:
        logger.error(f"❌ 𝐀𝐮𝐭𝐨-𝐩𝐚𝐧𝐞𝐥 𝐞𝐫𝐫𝐨𝐫: {e}")


@bot.message_handler(content_types=["document"])
def handle_file_upload(message):
    user_id = message.from_user.id
    if bot_locked and user_id not in admin_ids:
        bot.reply_to(message, B("⚠️ 𝐁𝐨𝐭 𝐢𝐬 𝐥𝐨𝐜𝐤𝐞𝐝."))
        return

    doc = message.document
    safe_name = sanitize_filename(doc.file_name if doc and doc.file_name else "")
    if not safe_name:
        bot.reply_to(message, B("⚠️ 𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐟𝐢𝐥𝐞 𝐧𝐚𝐦𝐞."))
        return

    file_ext = os.path.splitext(safe_name)[1].lower()
    if file_ext not in [".py", ".js", ".zip"]:
        bot.reply_to(message, B("⚠️ 𝐔𝐧𝐬𝐮𝐩𝐩𝐨𝐫𝐭𝐞𝐝 𝐟𝐢𝐥𝐞 𝐭𝐲𝐩𝐞. 𝐔𝐬𝐞 .𝐩𝐲, .𝐣𝐬, 𝐨𝐫 .𝐳𝐢𝐩"))
        return

    msg = bot.reply_to(message, ProgressAnimation.upload_animation()[0])
    try:
        file_info = bot.get_file(doc.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        user_folder = get_user_folder(user_id)
        file_path = os.path.join(user_folder, safe_name)
        with open(file_path, "wb") as f:
            f.write(downloaded_file)

        if file_ext == ".zip":
            handle_zip_file(downloaded_file, safe_name, user_id, user_folder, message)
        elif file_ext == ".py":
            save_user_file(user_id, safe_name, "py")
            show_required_modules(message, user_id, file_path)
            threading.Thread(target=run_script, args=(file_path, user_id, user_folder, safe_name, message)).start()
            threading.Thread(target=send_file_panel_after_upload, args=(message.chat.id, user_id, safe_name)).start()
        elif file_ext == ".js":
            save_user_file(user_id, safe_name, "js")
            threading.Thread(target=run_js_script, args=(file_path, user_id, user_folder, safe_name, message)).start()
            threading.Thread(target=send_file_panel_after_upload, args=(message.chat.id, user_id, safe_name)).start()
    except Exception as e:
        bot.edit_message_text(B(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐮𝐩𝐥𝐨𝐚𝐝𝐢𝐧𝐠 𝐟𝐢𝐥𝐞: {str(e)}"), message.chat.id, msg.message_id)


def handle_zip_file(file_content, file_name, user_id, user_folder, message):
    temp_dir = None
    try:
        temp_dir = tempfile.mkdtemp()
        zip_path = os.path.join(temp_dir, file_name)
        with open(zip_path, "wb") as f:
            f.write(file_content)
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            safe_extract_zip(zip_ref, temp_dir)

        extracted_files = []
        for root, _, names in os.walk(temp_dir):
            for name in names:
                if name == file_name:
                    continue
                extracted_files.append(os.path.relpath(os.path.join(root, name), temp_dir))

        py_files = [f for f in extracted_files if f.lower().endswith(".py")]
        js_files = [f for f in extracted_files if f.lower().endswith(".js")]

        main_script = None
        file_type = None
        for name in ["main.py", "bot.py", "app.py"]:
            if name in [os.path.basename(p) for p in py_files]:
                main_script = next(p for p in py_files if os.path.basename(p) == name)
                file_type = "py"
                break
        if not main_script and py_files:
            main_script = py_files[0]
            file_type = "py"
        elif not main_script and js_files:
            main_script = js_files[0]
            file_type = "js"

        if not main_script:
            bot.reply_to(message, B("❌ 𝐍𝐨 .𝐩𝐲 𝐨𝐫 .𝐣𝐬 𝐟𝐢𝐥𝐞 𝐟𝐨𝐮𝐧𝐝 𝐢𝐧 𝐙𝐈𝐏."))
            return

        for item in os.listdir(temp_dir):
            if item == file_name:
                continue
            src = os.path.join(temp_dir, item)
            dst = os.path.join(user_folder, item)
            if os.path.isdir(src):
                shutil.copytree(src, dst, dirs_exist_ok=True)
            else:
                shutil.copy2(src, dst)

        main_script = sanitize_relative_path(main_script)
        if not main_script:
            raise ValueError("Invalid main script path")
        save_user_file(user_id, main_script, file_type)
        main_script_path = safe_user_file_path(user_id, main_script)

        # Install requirements.txt from the extracted project folder(s)
        for req_path in dict.fromkeys([
            os.path.join(user_folder, "requirements.txt"),
            os.path.join(os.path.dirname(main_script_path), "requirements.txt"),
        ]):
            install_requirements_file(req_path, message.chat.id)

        if file_type == "py":
            show_required_modules(message, user_id, main_script_path)
            threading.Thread(target=run_script, args=(main_script_path, user_id, user_folder, main_script, message)).start()
        else:
            threading.Thread(target=run_js_script, args=(main_script_path, user_id, user_folder, main_script, message)).start()
        threading.Thread(target=send_file_panel_after_upload, args=(message.chat.id, user_id, main_script)).start()
    except Exception as e:
        bot.reply_to(message, B(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐩𝐫𝐨𝐜𝐞𝐬𝐬𝐢𝐧𝐠 𝐙𝐈𝐏: {str(e)}"))
    finally:
        if temp_dir and os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)


BUTTON_HANDLERS = {
    B("📤 𝐔𝐩𝐥𝐨𝐚𝐝"): lambda m: bot.reply_to(m, B("📤 𝐒𝐞𝐧𝐝 𝐲𝐨𝐮𝐫 .𝐩𝐲, .𝐣𝐬, 𝐨𝐫 .𝐳𝐢𝐩 𝐟𝐢𝐥𝐞.")),
    B("📂 𝐌𝐲 𝐅𝐢𝐥𝐞𝐬"): lambda m: show_user_files(m),
    B("⚡ 𝐒𝐩𝐞𝐞𝐝"): lambda m: check_speed(m),
    B("📊 𝐒𝐭𝐚𝐭𝐬"): lambda m: command_stats(m),
    B("👤 𝐏𝐫𝐨𝐟𝐢𝐥𝐞"): lambda m: show_profile(m),
    B("📦 𝐌𝐨𝐝𝐮𝐥𝐞"): lambda m: command_module(m),
    B("🔄 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐀𝐥𝐥"): lambda m: command_restart_all(m),
    B("👑 𝐀𝐝𝐦𝐢𝐧"): lambda m: bot.reply_to(m, B("👑 𝐀𝐃𝐌𝐈𝐍 𝐏𝐀𝐍𝐄𝐋"), reply_markup=create_admin_panel()),
    B("💳 𝐒𝐮𝐛𝐬"): lambda m: bot.reply_to(m, B("💳 𝐒𝐔𝐁𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍"), reply_markup=create_subscription_menu()),
    B("🔄 𝐑𝐞𝐜𝐨𝐯𝐞𝐫"): lambda m: command_recover_scripts(m),
    B("🚀 𝐑𝐞𝐬𝐭𝐚𝐫𝐭 𝐁𝐨𝐭"): lambda m: command_restart_bot(m),
}


@bot.message_handler(func=lambda message: message.text in BUTTON_HANDLERS)
def handle_button_click(message):
    handler = BUTTON_HANDLERS.get(message.text)
    if handler:
        handler(message)


def show_user_files(message):
    files = user_files.get(message.from_user.id, [])
    if not files:
        bot.reply_to(message, B("📭 𝐍𝐨 𝐟𝐢𝐥𝐞𝐬 𝐮𝐩𝐥𝐨𝐚𝐝𝐞𝐝 𝐲𝐞𝐭."))
        return
    markup = types.InlineKeyboardMarkup(row_width=1)
    for file_name, file_type in files:
        status = "🟢" if is_bot_running(message.from_user.id, file_name) else "🔴"
        markup.add(types.InlineKeyboardButton(B(f"{status} {file_name} ({file_type})"), callback_data=f"file_{message.from_user.id}_{file_name}"))
    bot.reply_to(message, B("📂 𝐘𝐨𝐮𝐫 𝐅𝐢𝐥𝐞𝐬:"), reply_markup=markup)


def check_speed(message):
    start_time = time.time()
    msg = bot.reply_to(message, B("🏃 𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠 𝐬𝐩𝐞𝐞𝐝..."))
    latency = round((time.time() - start_time) * 1000, 2)
    bot.edit_message_text(B(f"⚡ 𝐁𝐨𝐭 𝐒𝐩𝐞𝐞𝐝\n⏱️ 𝐋𝐚𝐭𝐞𝐧𝐜𝐲: {latency}𝐦𝐬"), message.chat.id, msg.message_id)


def show_profile(message):
    tier = get_user_tier(message.from_user.id)
    tier_info = TIER_SYSTEM[tier]
    bot.reply_to(
        message,
        B(f"👤 𝐈𝐃: `{message.from_user.id}`\n🎫 𝐓𝐢𝐞𝐫: {tier_info['icon']} {tier_info['name']}"),
        parse_mode="Markdown",
    )


@bot.callback_query_handler(func=lambda call: True)
def handle_callback_query(call):
    data = call.data
    try:
        if data == "upload":
            bot.answer_callback_query(call.id)
            bot.send_message(call.message.chat.id, B("📤 𝐒𝐞𝐧𝐝 𝐲𝐨𝐮𝐫 .𝐩𝐲, .𝐣𝐬, 𝐨𝐫 .𝐳𝐢𝐩 𝐟𝐢𝐥𝐞."))
        elif data == "check_files":
            show_user_files(call.message)
        elif data.startswith("instmod_all_"):
            install_all_modules_callback(call)
        elif data == "module_menu":
            module_menu_callback(call)
        else:
            bot.answer_callback_query(call.id)
    except Exception as e:
        logger.error(f"❌ 𝐄𝐫𝐫𝐨𝐫 𝐢𝐧 𝐜𝐚𝐥𝐥𝐛𝐚𝐜𝐤: {e}")


def cleanup():
    for _, script_info in list(bot_scripts.items()):
        try:
            kill_process_tree(script_info)
        except Exception:
            pass


atexit.register(cleanup)

if __name__ == "__main__":
    logger.info("🚀 𝐇𝐎𝐒𝐓𝐈𝐍𝐆 𝐁𝐎𝐓 𝐕𝐄𝐑𝐒𝐈𝐎𝐍 𝟑.𝟏 𝐒𝐓𝐀𝐑𝐓𝐈𝐍𝐆...")
    keep_alive()
    threading.Thread(target=recovery_system.recover_all_scripts).start()
    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=30)
        except Exception as e:
            logger.error(f"⚠️ Polling error: {e}")
            time.sleep(5)
