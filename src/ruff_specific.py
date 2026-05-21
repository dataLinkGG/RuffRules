def append_to_path(base, extra):
    return base + [extra]


def describe_value(value):
    return f"value is {repr(value)}"


def first_element(items):
    return list(items)[0]
