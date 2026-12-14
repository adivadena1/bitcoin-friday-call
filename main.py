"""Bitcoin Next Friday: one exact USD number, one concrete reason.

Writes the single entry line to /output/entry.txt (gate: 1-160 chars).
Data behind the call (checked 2026-12-14):
- BTC spot ~$46,740 at 19:00 UTC, down on the day after a $47,568 weekly
  close on Dec 13, the first green week after nine down weeks.
- US spot BTC ETFs took in ~$571M in the week to Dec 11 (first inflow week
  after six outflow weeks), then flowed out again Thu-Fri (~$238M).
- Dated catalysts: Bank of England and ECB decisions Thu Dec 17 and the
  Bank of Japan on Fri Dec 18, each expected to hike 25bp, so the hikes
  themselves are priced in; the missing ETF bid is the binding constraint.
"""
import os

LINE = (
    "BTC $46,180 on Fri Dec 18: the returning ETF bid faded Thu-Fri, so "
    "largely priced-in Thu BoE/ECB and Fri BoJ hikes land with no marginal buyer underneath."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
