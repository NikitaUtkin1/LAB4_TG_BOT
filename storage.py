import json
import os

SETTINGS_FILE = 'user_settings.json'


def load_settings() -> dict:
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_settings(settings: dict):
    with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(settings, f, ensure_ascii=False, indent=4)


def get_user_category(user_id: int) -> str:
    settings = load_settings()
    return settings.get(str(user_id), {}).get('category', '')


def set_user_category(user_id: int, category: str):
    settings = load_settings()
    if str(user_id) not in settings:
        settings[str(user_id)] = {}
    settings[str(user_id)]['category'] = category
    save_settings(settings)
