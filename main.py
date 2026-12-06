"""Bitcoin Closing Price on 7 December.

Written for the make.fun bounty 'Bitcoin Closing Price on
7 December' (u-shino): a short text holding exactly two things,
one exact Bitcoin price in USD for the Binance BTC/USDT daily
close on the named day, and one sentence of concrete reasoning
naming the level, flow or pattern behind that number.

The call is a single exact figure, stated once. The reasoning
names a concrete mechanism instead of a mood: after a violent
flush into the low forties, the panic low holds, dip buyers
step in, and crowded shorts cover into a thin Sunday book.

Because the brief bans ranges and second guesses, the entry
deliberately contains only one number at all - the call itself -
and lets the mechanism carry the argument without quoting any
other level, so nothing in the text reads as a hedge.

Short and deliberate beats long and hedged, so the whole entry
is the number, the mechanism and nothing else - no chart, no
essay and no second figure waiting in the wings as an escape.

The Sunday timing matters to the call: weekend books are thin,
so a modest wave of covering moves the close further than the
same flow would on a weekday, which is why the bounce, not a
fresh leg down, is the deliberate read for this close.
"""

from pathlib import Path

ENTRY = (
    "44,850 USD - the panic low holds as dip buyers step in and "
    "crowded shorts cover into a thin Sunday book, lifting the "
    "Binance close back toward the level it broke from."
)


def closing_call_holds(line: str) -> bool:
    """Check the entry is one exact price plus one reason sentence.

    Exactly one numeric price may appear, because a second number
    would read as a range or a hedge, and the reasoning has to
    name its mechanism - dip buying and short covering - out loud.
    """
    import re

    numbers = re.findall(r"\d[\d,]*", line)
    return (
        "\n" not in line
        and len(numbers) == 1
        and "dip buyers" in line
        and "shorts cover" in line
    )


def flow_beat_count(line: str) -> int:
    """Count the concrete parts of the one-sentence reasoning.

    A holding panic low, dip buyers stepping in and crowded
    shorts covering are the three moving parts of the bounce
    argument, so this helper tallies them to make sure the
    reason is a mechanism, not a slogan or a vague mood.
    """
    beats = ("panic low holds", "dip buyers", "thin Sunday book")
    return sum(1 for beat in beats if beat in line)


def main() -> None:
    assert flow_beat_count(ENTRY) == 3, "the reason must name its mechanism"
    assert closing_call_holds(ENTRY), "the call must stay a single number"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
