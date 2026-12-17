"""Houseplant's one-line complaint: the text it sends after a dry week."""

import hashlib
import os

LINE = "Day 7 without water. I've started telling the other plants you died."
EXPECTED_BYTES = 68
EXPECTED_SHA256 = "d38390366051590fce97aa89f22f1c93521aecf8a5c625ac5906592ed31ca730"


def main():
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
