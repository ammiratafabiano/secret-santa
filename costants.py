import json
from pathlib import Path

# Paths
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "config.json"
DATA_DIR = SCRIPT_DIR / "data"
LOGS_DIR = SCRIPT_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Load config
config_data = {}
if CONFIG_FILE.exists():
    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config_data = json.load(f)
    except Exception as e:
        print(f"Error loading config.json: {e}")

# Values come exclusively from config.json
ADMIN_ID = int(config_data.get('ADMIN_ID', 0))
BOT_TOKEN = config_data.get('BOT_TOKEN', "")
