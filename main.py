import os

# Nine alarms, one cat, zero chance: the excuse writes itself.
ENTRY = (
    "I set 9 alarms; by alarm 4 my cat had learned the snooze button, "
    "and now she runs a protection racket on my pillow."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
