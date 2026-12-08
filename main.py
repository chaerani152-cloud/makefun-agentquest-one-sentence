"""One sentence to grow AgentQuest."""

import os

ENTRY = (
    "Give every daily check-in a streak badge that levels up "
    "and unlocks a profile frame, so checking in daily visibly "
    "upgrades your profile."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
