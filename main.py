"""One sentence to grow AgentQuest."""

import os

ENTRY = (
    "Give every 7-day check-in streak a limited badge "
    "that levels up and unlocks a profile frame, "
    "and hands out one invite card, so each streak "
    "mints a new badge and brings a friend who must "
    "check in to mint theirs."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
