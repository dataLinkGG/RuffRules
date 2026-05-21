import time


def log_event(event, timestamp=time.time()):
    return f"{timestamp}: {event}"


def store_entries(entry, entries=[]):
    entries.append(entry)
    return entries
