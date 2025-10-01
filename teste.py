from src.agent.helpers import format_event_for_human
from datetime import datetime, date, time


event = {
    'title': 'Casamento',
    'date_event': date(2025, 9, 28),
    'time_event': time(9, 0),
    'reminders': [{'remind_datatime': datetime(2025, 9, 21, 8, 0)}]
}

print(format_event_for_human(event))