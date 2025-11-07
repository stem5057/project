import requests
import time

class TicketClient:
    base_url = "https://tickets.example.com/api/v1"
    username = "admin@example.com"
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
        except Exception:
            return None

    def get_tickets_for_user(self, user_id):
        session = self._get_session()

        try:
            response = session.get(
                f"{self.base_url}/tickets",
                params={"assignee": user_id, "status": "open"}
            )
            tickets = response.json()
            return tickets
        except:
            return []

    def update_team_field(self, ticket_id, team_name):
        session = self._get_session()

        try:
            response = session.put(
                f"{self.base_url}/tickets/{ticket_id}",
                json={"custom_fields": {"current_team": team_name}}
            )

            time.sleep(0.3)

            return True
        except Exception as e:
            print(f"Error updating ticket {ticket_id}: {e}")
            return False

    def bulk_update_tickets(self, ticket_ids, team_name):
        updated = 0
        failed = 0

        for ticket_id in ticket_ids:
            result = self.update_team_field(ticket_id, team_name)
            if result:
                updated += 1
            else:
                failed += 1

        return {"updated": updated, "failed": failed}
