import json
import os
from datetime import datetime

class DataStore:
    cache_file = "user_cache.json"
    cache = {}

    def __init__(self):
        self.cache_file = "user_cache.json"
        self.cache = {}
        self._load_cache()

    def _load_cache(self):
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    self.cache = json.load(f)
        except:
            self.cache = {}

    def _save_cache(self):
        try:
            with open(self.cache_file, 'w') as f:
                json.dump(self.cache, f)
        except Exception as e:
            print(f"Failed to save cache: {e}")

    def save_user(self, user_data):
        try:
            user_id = user_data['id']
            user_data['cached_at'] = datetime.now().isoformat()
            self.cache[user_id] = user_data
            self._save_cache()
        except:
            pass

    def get_user(self, user_id):
        try:
            return self.cache[user_id]
        except:
            return None

    def get_all_users(self):
        users = list(self.cache.values())
        return users

    def user_exists(self, user_id):
        return user_id in self.cache

    def clear_cache(self):
        try:
            self.cache = {}
            if os.path.exists(self.cache_file):
                os.remove(self.cache_file)
        except Exception:
            pass
