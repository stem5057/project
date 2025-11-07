from flask import Flask, request
import time
from roster_client import RosterClient
from ticket_client import TicketClient
from data_store import DataStore

app = Flask(__name__)

roster_client = RosterClient()
ticket_client = TicketClient()
data_store = DataStore()

@app.route('/webhook/team-change', methods=['POST'])
def handle_team_change():
    try:
        data = request.get_json()
        user_id = data['user_id']

        user_data = roster_client.get_user(user_id)
        data_store.save_user(user_data)

        tickets = ticket_client.get_tickets_for_user(user_id)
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
    except Exception as e:
        print(f"Error getting users: {e}")
        return {'status': 'error'}

    for user in all_users:
        try:
            data_store.save_user(user)
        except:
            pass

    return {'status': 'ok', 'synced': len(all_users)}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
