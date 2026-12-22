"""Print one strange Christmas gift tag (120 characters or fewer)."""

TAG = (
    "To: Dad. From: the smoke alarm. "
    "I screamed at the turkey; you called it seasoning. "
    "Merry Christmas. Batteries inside."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, "gift tag must fit the 120-character gate"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TAG)
    except OSError:
        pass  # local run without the harness output directory
    print(TAG)


if __name__ == "__main__":
    main()
