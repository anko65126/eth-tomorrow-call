"""One committed ETH call for tomorrow: direction, catalyst, invalidation."""

from pathlib import Path

SPOT_NOW = 1433
BOUNCE_CAP = 1467
WEEKLY_SLIDE_PCT = 13
TARGET = 1385
INVALIDATION = 1470


def compose_call():
    # Every bounce this week died under the same cap while the slide
    # deepened, so the call stays short until that cap breaks.
    first = (
        f"ETH closes tomorrow lower, near ${TARGET:,}: sellers have capped "
        f"every bounce at ${BOUNCE_CAP:,} while the 7-day slide runs at "
        f"{WEEKLY_SLIDE_PCT}%, and spot demand keeps thinning."
    )
    second = f"A daily close above ${INVALIDATION:,} proves this call wrong."
    # Two sentences only: the call, then the level that kills it.
    return (first + " " + second).strip()


def run():
    call = compose_call()
    assert SPOT_NOW < BOUNCE_CAP < INVALIDATION
    assert len(call) <= 240, len(call)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(call, encoding="utf-8")


if __name__ == "__main__":
    run()
