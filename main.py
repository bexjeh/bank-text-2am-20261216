"""2 A.M. Bank Text: one line from the account itself, after the impulse buy."""
import os as _os_for_the_two_am_alert

# The account speaks first, names the damage, and lands the rent twist last.
BANK_TEXT_AT_2AM = (
    "2:13 a.m. — it's your checking account: $243.17 at SwordDepot just "
    "approved, balance $19.86. Congrats, you can now defend the apartment "
    "rent was supposed to keep. Sleep was free."
)


def _deliver_the_bank_text() -> None:
    out_dir = _os_for_the_two_am_alert.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if _os_for_the_two_am_alert.path.isdir("/output") else "."
    )
    _os_for_the_two_am_alert.makedirs(out_dir, exist_ok=True)
    target = _os_for_the_two_am_alert.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(BANK_TEXT_AT_2AM)


if __name__ == "__main__":
    _deliver_the_bank_text()
