"""Walks a range of finished matches, page by page, and compares the closing price with the result.

    export TT_API_KEY=...        # needs a paid plan: https://tabletennisdata.dev/docs/plans
    python history.py czech 2026-12-01 2026-12-07

The closing prices need a plan with prices; without one the matches come with empty prices.
"""
import os
import sys

from client import Client


def finished(client, league, first_day, last_day):
    params = {"league": league, "from": first_day, "to": last_day, "limit": 500}
    while True:
        page = client.get("/v1/matches/history", **params)
        yield from page["matches"]
        if not page["has_more"]:
            return
        params["cursor"] = page["cursor"]


def main():
    if len(sys.argv) != 4 or "TT_API_KEY" not in os.environ:
        sys.exit(__doc__)
    league, first_day, last_day = sys.argv[1:]
    total, priced, expected, won = 0, 0, 0.0, 0
    for match in finished(Client(os.environ["TT_API_KEY"]), league, first_day, last_day):
        total += 1
        if not match["close_home"] or match["close_home"] == match["close_away"]:
            continue  # no price, or no favourite
        home, away = 1 / match["close_home"], 1 / match["close_away"]
        priced += 1
        expected += max(home, away) / (home + away)
        won += (match["sets_home"] > match["sets_away"]) == (home > away)
    print(f"{total} finished matches, {priced} with a closing price and a favourite")
    if priced:
        print(f"the price expected {expected / priced:.1%} of favourites to win, {won / priced:.1%} did")


if __name__ == "__main__":
    main()
