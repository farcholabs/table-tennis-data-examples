# Table tennis data examples

Small Python programs that read table tennis results, player history and bookmaker prices.

| Program | What it does | Needs |
|---|---|---|
| `calibration.py` | Compares what bet365's price expected with what happened, on a public sample of 390 Czech Liga Pro matches | Nothing |
| `client.py` | Lists today's matches of a league with the current price of each bookmaker | A free key |
| `history.py` | Walks a range of finished matches, page by page, and does the same comparison on closing prices | A paid plan |

## Watch it first

| Video | What it shows |
|---|---|
| [Your first match in one minute](https://www.youtube.com/watch?v=MXVCTtGw-_k) | The free key, one request and the answer, field by field, then the same in Python |
| [Asking Claude about a live match](https://www.youtube.com/watch?v=m5KuVucO7tY) | A real conversation over our MCP server, point by point |
| [Live scores](https://tabletennisdata.dev/docs/changes?utm_source=github&utm_medium=repo&utm_campaign=data-api) | Asking again, reading only what changed, and the WebSocket |
| [One match from open to close](https://tabletennisdata.dev/docs/odds-coverage?utm_source=github&utm_medium=repo&utm_campaign=data-api) | Every price change with its time, and the margin taken out in Python |
| [A backtest without data leakage](https://tabletennisdata.dev/docs/datasets?utm_source=github&utm_medium=repo&utm_campaign=data-api) | Why each row stops one minute before the start, and how to check it in pandas |

## Run the first one now

No key, no account and no packages:

```
python calibration.py
```

```
390 matches, 326 with a bet365 favourite before the start
the price expected 191.3 favourites to win, 191 did
```

It takes the last bet365 price before each start, removes the bookmaker's margin and adds up the probabilities. The sum is how many favourites should have won if the price were right.

## Read today's matches

```
pip install -r requirements.txt
export TT_API_KEY=your_key
python client.py czech
```

The leagues are `setka`, `elite`, `czech`, `ttcup`, `setka_w` and `challenger`: Setka Cup, TT Elite Series, Czech Liga Pro, TT Cup, Setka Cup Women and Challenger Series.

A key is free, with no card, and gives 100 requests a day: [get one](https://tabletennisdata.dev/sign-up?utm_source=github&utm_medium=repo&utm_campaign=data-api).

## The sample

Two complete days of Czech Liga Pro, 15 January and 10 December 2026: every match with its set scores, and 3,432 match-winner prices recorded before the start from bet365, Fonbet, DraftKings and bwin, each with the time it was set. Matches without a price are included, so nothing was selected for you.

- [Download it](https://tabletennisdata.dev/samples/tt-lossbeater-czech-sample.zip) (ZIP, 190 KB)
- [What each column holds](https://tabletennisdata.dev/docs/table-tennis-dataset?utm_source=github&utm_medium=repo&utm_campaign=data-api)

## More

- [API documentation](https://tabletennisdata.dev/docs?utm_source=github&utm_medium=repo&utm_campaign=data-api) and its [OpenAPI file](https://api.tt-lossbeater.com/openapi.json)
- [Which share of matches had a price](https://tabletennisdata.dev/docs/odds-coverage?utm_source=github&utm_medium=repo&utm_campaign=data-api), by league and month, gaps included
- [The API from Claude, Cursor and other assistants](https://tabletennisdata.dev/docs/mcp?utm_source=github&utm_medium=repo&utm_campaign=data-api), over MCP
- [Tennis data examples](https://github.com/farcholabs/tennis-data-examples), in Python and JavaScript, for our other API

The code is under the MIT license. The data is not covered by it: the [terms of service](https://tt-lossbeater.com/legal/terms-of-service) apply.

We run this API: the repository is published by Farcholabs LLC, the company behind it.

Odds are market data, not advice. 18+. Gamble responsibly.
