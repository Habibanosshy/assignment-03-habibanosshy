from datetime import date
import re
import sys
import inflect

p = inflect.engine()


def main():
    birth_str = input("Date of Birth: ").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", birth_str):
        sys.exit("Invalid date")

    try:
        year, month, day = map(int, birth_str.split("-"))
        birth = date(year, month, day)
    except ValueError:
        sys.exit("Invalid date")

    if birth > date.today():
        sys.exit("Invalid date")

    minutes = get_minutes(birth, date.today())
    print(f"{p.number_to_words(minutes, andword='').capitalize()} minutes")


def get_minutes(birth, today):
    return (today - birth).days * 24 * 60


if __name__ == "__main__":
    main()
