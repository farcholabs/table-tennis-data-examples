"""Does the bookmaker's favourite win as often as its price says?

Reads the public sample (390 Czech Liga Pro matches, two complete days), keeps the last
bet365 price before each start, removes the margin and compares it with the results.
No key and no packages needed: python calibration.py
"""
import csv
import io
import urllib.request
import zipfile

SAMPLE = "https://tabletennisdata.dev/samples/tt-lossbeater-czech-sample.zip"
DAYS = ("2026-01-15", "2026-12-10")


def download():
    request = urllib.request.Request(SAMPLE, headers={"User-Agent": "table-tennis-data-examples"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return zipfile.ZipFile(io.BytesIO(response.read()))


def rows(archive, name):
    with archive.open(name) as raw:
        yield from csv.DictReader(io.TextIOWrapper(raw, "utf-8"))


def last_prices(archive, book="bet365"):
    """The last price of a bookmaker before each start, by match."""
    last = {}
    for day in DAYS:
        for tick in rows(archive, f"czech-{day}-winner-ticks.csv"):
            if tick["book"] != book or not tick["home_odds"] or tick["price_at_utc"] >= tick["kickoff_utc"]:
                continue
            seen = last.get(tick["match_id"])
            if seen is None or tick["price_at_utc"] > seen["price_at_utc"]:
                last[tick["match_id"]] = tick
    return last


def main():
    archive = download()
    matches = {m["match_id"]: m for day in DAYS for m in rows(archive, f"czech-{day}-matches.csv")}
    expected, won, count = 0.0, 0, 0
    for match_id, tick in last_prices(archive).items():
        match = matches[match_id]
        home, away = 1 / float(tick["home_odds"]), 1 / float(tick["away_odds"])
        if home == away or not match["sets_home"]:
            continue  # no favourite, or no result
        count += 1
        expected += max(home, away) / (home + away)  # the price without the bookmaker's margin
        won += (int(match["sets_home"]) > int(match["sets_away"])) == (home > away)
    print(f"{len(matches)} matches, {count} with a bet365 favourite before the start")
    print(f"the price expected {expected:.1f} favourites to win, {won} did")


if __name__ == "__main__":
    main()
