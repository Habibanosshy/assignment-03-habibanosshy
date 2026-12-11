import re


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\.(\d+)", ip.strip())
    if not match:
        return False

    for part in match.groups():
        if len(part) > 1 and part.startswith("0"):
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False

    return True


if __name__ == "__main__":
    main()
from numb3rs import validate


def test_valid_ips():
    assert validate("127.0.0.1") is True
    assert validate("255.255.255.0") is True
    assert validate("0.0.0.0") is True


def test_out_of_range():
    assert validate("256.0.0.1") is False
    assert validate("1.2.3.1000") is False
    assert validate("512.512.512.512") is False


def test_invalid_format():
    assert validate("cat") is False
    assert validate("1.2.3") is False
    assert validate("1.2.3.4.5") is False
    assert validate("192.168.001.1") is False
