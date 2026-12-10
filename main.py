"""One sentence to grow AgentQuest.

Idea: turn the daily check-in into a small daily reward loop. Each
check-in gives the player a scratch card revealing one random badge
fragment, and a limited-edition badge is minted only when a player
collects all seven fragments from seven consecutive check-ins. That
ties the badge directly to the check-in streak, so missing a day
costs progress and coming back every day feels rewarding.
"""

# One sentence, 191 characters, written exactly as-is, no trailing newline.
SENTENCE = "Give each daily check-in a scratch card revealing one random badge fragment, and mint a limited-edition badge only when a player collects all seven fragments from seven consecutive check-ins."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
