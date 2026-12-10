import os

ENTRY_TEXT = (
    "Dear future me,\n"
    "\n"
    "Remember 2 a.m., the phone glowing, one red candle after another, "
    "and you sold half your ETH because the chat was screaming. "
    "By morning it had bounced, and buying back cost you $340 and a night's sleep.\n"
    "\n"
    "You didn't lose to the market. You lost to panic at 2 a.m.\n"
    "\n"
    "So now: no trades after midnight. Sleep first. Check in the morning, "
    "in daylight, with coffee.\n"
    "\n"
    "If you are reading this years from now, still holding and still "
    "sleeping, it worked. - Me"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
