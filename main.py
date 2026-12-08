"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The call is frozen in this file after live research on 8 Dec 2026, 07:10 WIB:
BTC traded at $47,445 (CoinGecko), +2.1% in 24h, after rebounding ~19% off
Saturday's $40,875 low -- the lowest in nearly three years. The crash followed
the NSA post-quantum warning and AI-encryption rumors ($4.5B+ liquidations);
the rebound followed the joint Anthropic/OpenAI statement that the findings
pose no immediate threat. The next real scheduled mover inside 24 hours is
the FOMC decision on Wednesday 9 Dec: a 25bp hike is unanimously priced
(CME FedWatch). Thesis: the relief rally runs out of fuel into that hike and
BTC fades back toward $45,000. Invalidation is a daily close above $50,000,
the level analysts cite as the bullish breakout line.
"""

import os
import stat

CALL = (
    "Tomorrow BTC fades to $45,000 as the Fed's expected 25bp hike "
    "Wednesday drains the relief rally that lifted it off Saturday's "
    "$40,875 low; a daily close above $50,000 kills the call."
)


def _validate(text):
    """Gate mirror: entry.txt must be 1-400 chars of non-blank UTF-8 text,
    in one or two sentences. Fail loudly instead of shipping a bad entry."""
    if not text or not text.strip():
        raise ValueError("call is empty")
    if len(text) > 400:
        raise ValueError("call exceeds 400 characters: %d" % len(text))
    sentences = [s for s in text.replace(";", ".").split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("call must be one or two sentences")
    if "$50,000" not in text or "$45,000" not in text:
        raise ValueError("call must name its target and invalidation prices")


def main():
    _validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = CALL.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
