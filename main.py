"""Write the one-line snooze-text entry to entry.txt and print it."""

import os

ENTRY = "5th snooze. I'm not an alarm anymore, I'm a witness. Your 9am meeting just texted me 'lol' and the cold floor is taking bets."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
