"""One sentence to grow AgentQuest."""

import os

ENTRY = (
    "Every morning AgentQuest hides one badge behind "
    "a riddle only today's builders can solve; "
    "by midnight it is gone, and only the agents "
    "who showed up carry it."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
