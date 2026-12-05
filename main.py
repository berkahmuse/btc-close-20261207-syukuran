"""Syukuran entry: Bitcoin's 7 December Binance BTC/USDT daily close.

One exact price, one sentence of reasoning: seller exhaustion after a
capitulation wick, met by Monday dip buying and short covering, capped
by overhead supply from trapped longs.
"""

import os


def build_entry() -> str:
    price = "$43,917"
    when = "for the 7 December close"
    reason = (
        "Friday's capitulation wick marks seller exhaustion, so Monday "
        "dip buying and short covering reclaim the weekend midpoint, "
        "but trapped longs selling overhead keep the rebound measured."
    )
    return f"{price} {when} \u2014 {reason}"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 240, len(entry)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
