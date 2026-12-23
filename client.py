"""Today's matches of a league and the current price of each bookmaker.

    export TT_API_KEY=...        # free: https://tabletennisdata.dev/sign-up
    python client.py czech

The free key gives 100 requests a day; each match below costs one.
"""
import os
import sys

import requests

API = "https://api.tt-lossbeater.com"
LEAGUES = ("setka", "elite", "czech", "ttcup", "setka_w", "challenger")
SHOWN = 5


class Client:
    def __init__(self, key):
        self.session = requests.Session()
        self.session.headers["x-api-key"] = key

    def get(self, path, **params):
        response = self.session.get(API + path, params=params, timeout=10)
        response.raise_for_status()
        return response.json()["data"]


def winner_prices(client, match_id):
    """(bookmaker, home price, away price) for the match winner."""
    for book in client.get(f"/v1/matches/{match_id}/odds")["books"]:
        for market in book["markets"]:
            if market["market"] == "winner" and market["current"]:
                yield book["book"], market["current"]["home"], market["current"]["away"]


def main():
    league = sys.argv[1] if len(sys.argv) > 1 else "czech"
    if league not in LEAGUES:
        sys.exit(f"league must be one of: {', '.join(LEAGUES)}")
    if "TT_API_KEY" not in os.environ:
        sys.exit("set TT_API_KEY first; a free key: https://tabletennisdata.dev/sign-up")
    client = Client(os.environ["TT_API_KEY"])
    matches = client.get("/v1/matches", league=league, per_page=500)["matches"]
    ahead = [m for m in matches if m["status"] == "scheduled"]
    print(f"{len(matches)} matches today, {len(ahead)} still to be played")
    for match in ahead[:SHOWN]:
        print(match["kickoff"], match["home_name"], "v", match["away_name"])
        for book, home, away in winner_prices(client, match["id"]):
            print(f"    {book:<12}{home:>7}{away:>7}")


if __name__ == "__main__":
    main()
