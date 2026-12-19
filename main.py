"""Two hours late, one perfect excuse.

The joke is the paperwork: the brain treated a dream quote as an
approved leave request, so the apology reads like a status update.
Each fragment below is one beat of that story, in order.
"""

APOLOGY = "Boss, sorry — "
DREAM_STANDUP = "I attended standup in my dream, "
DREAM_QUOTE = "you said 'take the morning off,' "
BRAIN_FILING = "and my brain filed it as approved. "
SIGN_OFF = "Omw."


def excuse() -> str:
    """Join the beats: apology, dream standup, dream quote, filing, exit."""
    beats = [APOLOGY, DREAM_STANDUP, DREAM_QUOTE, BRAIN_FILING, SIGN_OFF]
    return "".join(beats)


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
