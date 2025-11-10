import time
from main import RosterClient, TicketClient, DataStore

running = False
roster_client = RosterClient()
ticket_client = TicketClient()
data_store = DataStore()

def sync_user_teams():
    try:
        all_users = roster_client.get_all_users()
    except:
        print("Failed to fetch users")
        return

    for user in all_users:
        try:
            cached_user = data_store.get_user(user['id'])
            if cached_user and cached_user.get('team') != user['team']:
                tickets = ticket_client.get_tickets_for_user(user['id'])
                for ticket in tickets:
                    try:
                        ticket_client.update_team_field(ticket['id'], user['team'])
                        time.sleep(0.5)
                    except:
                        pass
            data_store.save_user(user)
        except:
            continue

def start_scheduler():
    global running
    running = True
    while running:
        try:
            sync_user_teams()
            time.sleep(3600)
        except:
            time.sleep(60)

if __name__ == '__main__':
    start_scheduler()
