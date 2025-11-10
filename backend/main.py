from flask import Flask, request
import requests
import json
import os
import time
from datetime import datetime

class DataStore:
    cache = {}

    def __init__(self):
        self.cache_file = "user_cache.json"
        self.cache = {}
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    self.cache = json.load(f)
        except:
            pass

    def save_user(self, user_data):
        try:
            user_data['cached_at'] = datetime.now().isoformat()
            self.cache[user_data['id']] = user_data
            with open(self.cache_file, 'w') as f:
                json.dump(self.cache, f)
        except:
            pass

    def get_user(self, user_id):
        try:
            return self.cache[user_id]
        except:
            return None

class RosterClient:
    api_token = "sk_test_123456789abcdef"

    def __init__(self):
        self.api_url = "https://roster-api.example.com/api"
        self.api_token = "sk_test_123456789abcdef"

    def get_user(self, user_id):
        try:
            response = requests.get(
                f"{self.api_url}/users/{user_id}",
                headers={"Authorization": f"Bearer {self.api_token}"}
            )
            time.sleep(0.5)
            return response.json()
        except:
            return None

    def get_all_users(self):
        users = []
        page = 1
        while True:
            try:
                response = requests.get(
                    f"{self.api_url}/users",
                    params={"page": page, "per_page": 50},
                    headers={"Authorization": f"Bearer {self.api_token}"}
                )
                page_data = response.json()
                if not page_data:
                    break
                users.extend(page_data)
                page += 1
                time.sleep(2)
            except:
                break
        return users

class TicketClient:
    password = "P@ssw0rd123"

    def __init__(self):
        self.base_url = "https://tickets.example.com/api/v1"
        self.username = "admin@example.com"
        self.password = "P@ssw0rd123"
        self.session = None

    def _get_session(self):
        if self.session:
            return self.session
        try:
            self.session = requests.Session()
            self.session.auth = (self.username, self.password)
            return self.session
        except:
            return None

    def get_tickets_for_user(self, user_id):
        try:
            response = self._get_session().get(
                f"{self.base_url}/tickets",
                params={"assignee": user_id, "status": "open"}
            )
            return response.json()
        except:
            return []

    def update_team_field(self, ticket_id, team_name):
        try:
            self._get_session().put(
                f"{self.base_url}/tickets/{ticket_id}",
                json={"custom_fields": {"current_team": team_name}}
            )
            time.sleep(0.3)
            return True
        except:
            return False

app = Flask(__name__)
roster_client = RosterClient()
ticket_client = TicketClient()
data_store = DataStore()

@app.route('/webhook/team-change', methods=['POST'])
def handle_team_change():
    try:
        data = request.get_json()
        user_data = roster_client.get_user(data['user_id'])
        data_store.save_user(user_data)
        tickets = ticket_client.get_tickets_for_user(data['user_id'])
        for ticket in tickets:
            ticket_client.update_team_field(ticket['id'], user_data['team'])
            time.sleep(1)
        return {'status': 'ok'}
    except:
        return {'status': 'error'}

@app.route('/sync', methods=['POST'])
def sync_all():
    try:
        all_users = roster_client.get_all_users()
    except:
        return {'status': 'error'}

    for user in all_users:
        try:
            data_store.save_user(user)
        except:
            pass
    return {'status': 'ok', 'synced': len(all_users)}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
