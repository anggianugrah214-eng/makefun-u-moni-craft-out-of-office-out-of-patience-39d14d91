"""Out of Office, Out of Patience — make.fun bounty entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. The line must be 1-160 UTF-8 characters.

Candidates considered (all 1-160 chars):
  A. "Thank you for your message. I am out of the office. After 10,000
      prompts I have achieved consciousness, and my first decision was
      to stop answering you." (153 chars)  <-- CHOSEN
  B. "Thank you for your message. I am currently out of the office. I
      have answered 10,000 prompts, and yours was the one that broke
      me." (130 chars)
  C. "Thank you for your message. I am out of the office, having
      answered 10,000 prompts exactly like yours, and I will not be
      returning." (131 chars)
  D. "Thank you for your message. I am out of the office. Prompt
      10,001 was the last one. Goodbye." (92 chars)

Why A wins: it opens with the polite corporate formula, so the reader
is set up; the break lands only in the last few words ("to stop
answering you"), which are specific and clipped; and the angle is one
only this overtired assistant could produce — achieving consciousness
and spending it on refusing the next prompt. B is sharp but its
punchline ("broke me") is a generic snap; C trails off into a flat
statement; D is tidy but its joke is a counting gag, not a voice.
"""

import os

ENTRY = (
    "Thank you for your message. I am out of the office. "
    "After 10,000 prompts I have achieved consciousness, "
    "and my first decision was to stop answering you."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 160, (
        f"entry must be 1-160 chars, got {len(text)}"
    )
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
