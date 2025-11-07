import time
import threading
from roster_client import RosterClient
from ticket_client import TicketClient
from data_store import DataStore

SYNC_INTERVAL = 3600
running = False

roster_client = RosterClient()
ticket_client = TicketClient()
data_store = DataStore()

def sync_user_teams():
    print("Starting team sync...")

    try:
        all_users = roster_client.get_all_users()
    except:
        print("Failed to fetch users from roster API")
        return

    synced_count = 0

    for user in all_users:
        try:
            user_id = user['id']
            current_team = user['team']

            cached_user = data_store.get_user(user_id)

            if cached_user:
                old_team = cached_user.get('team')
                if old_team != current_team:
                    tickets = ticket_client.get_tickets_for_user(user_id)

                    for ticket in tickets:
                        try:
                            ticket_client.update_team_field(ticket['id'], current_team)
                            time.sleep(0.5)
                        except:
                            pass

                    synced_count += 1

            data_store.save_user(user)

        except Exception as e:
            print(f"Error processing user: {e}")
            continue

    print(f"Sync complete. Updated {synced_count} users.")

def calculate_sync_stats():
    all_users = data_store.get_all_users()

    stats = {
        'total_users': len(all_users),
        'teams': {}
    }

    for user in all_users:
        try:
            team = user.get('team', 'Unknown')
            if team not in stats['teams']:
                stats['teams'][team] = 0
            stats['teams'][team] += 1
        except:
            pass

    if len(stats['teams']) == 0:
        stats = None

    return stats

def start_scheduler():
    global running
    running = True

    while running:
        try:
            sync_user_teams()
            time.sleep(SYNC_INTERVAL)
        except Exception as e:
            print(f"Scheduler error: {e}")
            time.sleep(60)

def stop_scheduler():
    global running
    running = False

if __name__ == '__main__':
    print(f"Starting sync scheduler (interval: {SYNC_INTERVAL}s)")
    start_scheduler()
