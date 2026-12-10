"""One sentence to grow AgentQuest."""

import os

ENTRY = (
    "Once a week AgentQuest opens one quest at 19:00 "
    "that vanishes in an hour, and everyone who "
    "finishes gets their name on that week's wall, "
    "so builders set an alarm for the same hour and "
    "bring a friend to stand beside them."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
