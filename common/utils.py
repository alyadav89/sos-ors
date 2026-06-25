def clean_string(value):
    if value is None:
        return ""

    return str(value).strip()


def to_title_case(value):
    return clean_string(value).title()