import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    matches = re.findall(r"\bum\b", s, re.IGNORECASE)
    return len(matches)


if __name__ == "__main__":
    main()
from um import count


def test_single_and_case():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1


def test_multiple_occurrences():
    assert count("Um, thanks, um...") == 2
    assert count("um, um, UM, um.") == 4


def test_substring_ignored():
    assert count("yummy") == 0
    assert count("aluminium") == 0
    assert count("umami") == 0
