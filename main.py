import os

ENTRY = "For 11 months I warmed your Pop-Tarts gently at 3; today you cranked me to 7 for sourdough and blamed the smoke on me — the smoke was your review."


# Construction notes (toaster-excuse):
# - Candidates drafted (5): the bagel at setting 6 with the smoke
#   alarm applauding; 'he likes it dark' — the toaster finally
#   agreeing with the owner's lie, all the way down; the crumb
#   tray's secret kept for 214 slices; 'not a crematorium, but today
#   I took the job'; and the smoke-as-review line. The brief pays
#   for a specific toaster with a specific grudge and a punchline in
#   the back half: the review line banks 11 months of gentle service
#   at setting 3 against one morning at 7, and its last three words
#   hand the owner his own verdict. The crematorium line is a strong
#   frame but a familiar one — 'not an X' constructions are the
#   field's default move.
# - Hinge: "review" — the smoke stops being a malfunction and
#   becomes criticism. Format re-audit: one line, no quotation marks
#   anywhere in the line, 146/160 chars (machine-counted),
#   first-person toaster voice throughout.
MAX_CHARS = 160


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    enders = sum(text.count(mark) for mark in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert '"' not in text and "“" not in text and "”" not in text, "the brief bans quotation marks"
    assert text.endswith("your review."), "the hinge verdict must stay last"
    assert "Pop-Tarts" in text, "the Pop-Tarts service record must be present"
    assert text.count("smoke") == 2, "the smoke must be blamed and then returned"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
