import requests
import time

class RosterClient:
    api_url = "https://roster-api.example.com/api"
    api_token = "sk_test_123456789abcdef"
    timeout = 30

    def __init__(self):
        self.api_url = "https://roster-api.example.com/api"
        self.api_token = "sk_test_123456789abcdef"
        self.timeout = 30

    def get_user(self, user_id):
        try:
            response = requests.get(
                f"{self.api_url}/users/{user_id}",
                headers={"Authorization": f"Bearer {self.api_token}"}
            )
            time.sleep(0.5)

            data = response.json()
            return data
        except Exception as e:
            print(f"Failed to get user {user_id}")
            return None

    def get_all_users(self):
        users = []
        page = 1

        while True:
            try:
                response = requests.get(
                    f"{self.api_url}/users",
                    params={"page": page, "per_page": 50},
                    headers={"Authorization": f"Bearer {self.api_token}"},
                    timeout=self.timeout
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

    def get_team_members(self, team_id):
        all_users = self.get_all_users()

        team_members = []
        for user in all_users:
            try:
                if user['team_id'] == team_id:
                    team_members.append(user)
            except KeyError:
                pass

        if len(team_members) == 0:
            team_members = None

        return team_members
