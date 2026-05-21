from typing import List, Optional


def collect_names(names: List[str]) -> Optional[str]:
    return names[0] if names else None


def format_greeting(name):
    return "Hello, {}".format(name)
