import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::(\d{2}))?\s+(AM|PM)$"
    match = re.fullmatch(pattern, s.strip())
    if not match:
        raise ValueError("Invalid time format")

    h1, m1, mer1, h2, m2, mer2 = match.groups()
    start_time = format_24h(int(h1), int(m1) if m1 is not None else 0, mer1)
    end_time = format_24h(int(h2), int(m2) if m2 is not None else 0, mer2)

    return f"{start_time} to {end_time}"


def format_24h(hour, minute, meridian):
    if not (1 <= hour <= 12) or not (0 <= minute <= 59):
        raise ValueError("Invalid hour or minute")

    if meridian == "AM":
        hour24 = 0 if hour == 12 else hour
    else:
        hour24 = 12 if hour == 12 else hour + 12

    return f"{hour24:02d}:{minute:02d}"


if __name__ == "__main__":
    main()
import pytest
from working import convert


def test_standard_conversion():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("10:30 PM to 8:50 AM") == "22:30 to 08:50"


def test_invalid_values():
    with pytest.raises(ValueError):
        convert("13:00 AM to 5:00 PM")
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:00 PM")
    with pytest.raises(ValueError):
        convert("0:00 AM to 5:00 PM")


def test_invalid_format():
    with pytest.raises(ValueError):
        convert("9:00 AM - 5:00 PM")
    with pytest.raises(ValueError):
        convert("09:00 to 17:00")
    with pytest.raises(ValueError):
        convert("cat")
