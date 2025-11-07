import time
from datetime import datetime

def retry_on_failure(func, max_retries=3):
    for i in range(max_retries):
        try:
            result = func()
            return result
        except:
            if i < max_retries - 1:
                time.sleep(2)
            else:
                return None

def validate_user_data(user_data):
    try:
        required_fields = ['id', 'name', 'email', 'team']
        for field in required_fields:
            if field not in user_data:
                return False
        return True
    except:
        return False

def format_timestamp(ts):
    try:
        if isinstance(ts, str):
            dt = datetime.fromisoformat(ts)
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        return str(ts)
    except Exception:
        return "Invalid timestamp"

def compare_teams(team1, team2):
    if team1 is None or team2 is None:
        return False

    try:
        return team1.lower().strip() == team2.lower().strip()
    except:
        return False

def batch_items(items, batch_size=50):
    batches = []
    current_batch = []

    for item in items:
        current_batch.append(item)

        if len(current_batch) >= batch_size:
            batches.append(current_batch)
            current_batch = []

    if len(current_batch) > 0:
        batches.append(current_batch)

    return batches
