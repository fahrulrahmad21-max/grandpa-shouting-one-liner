"""Write Grandpa's funniest one-line text to /output/entry.txt."""

CAPS_LOCK_COMPLAINT = "WHY IS EVERYONE SHOUTING IN THIS CHAT."
SUNDAY_PLAN = (
    "Also I am bringing extra chairs Sunday because your cousin sits "
    "like the furniture owes him money."
)
SIGN_OFF = "Love, Grandpa"

LINE = f"{CAPS_LOCK_COMPLAINT} {SUNDAY_PLAN} {SIGN_OFF}"


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 200"
    assert "\n" not in LINE, "entry must stay on one line"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
