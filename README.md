# IPL Cricket Analysis and Prediction System (2008–2026)

This project analyses 19 seasons of the Indian Premier League and predicts match winners, both before the match and during a run chase. The code, charts and explanations are in **[ipl_analysis.ipynb](ipl_analysis.ipynb)**.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook ipl_analysis.ipynb
```

## Data

The data comes from [Cricsheet](https://cricsheet.org) and covers 1,243 matches and 295,732 balls. `prepare_data.py` turns the original match files into two tables:

| File | Contents |
|---|---|
| `data/matches.csv` | One row per match: teams, toss, winner, target, umpires |
| `data/deliveries.csv.gz` | One row per ball: batter, bowler, runs, extras, wickets |

Contains information from Cricsheet, which is made available under the [Open Data Commons Attribution License](http://opendatacommons.org/licenses/by/1.0/). The full licence is in `data/LICENSE.txt`.

## Data cleaning

- **Missing cities:** 51 matches in Dubai and Sharjah, filled in from the stadium name.
- **Ties:** the super over winner is used as the match winner.
- **Abandoned matches:** 9 matches have no winner, so they are left out of win rates.
- **Renamed teams:** old names are merged, such as Delhi Daredevils into Delhi Capitals.
- **Super overs:** kept out of player and team totals.
- **Check:** in all 545 matches tested, the scores agree with the official winning margin.

## Findings

| Topic | Result |
|---|---|
| Most titles | Chennai Super Kings and Mumbai Indians, 5 each |
| Best win rate | Gujarat Titans, 61% (since 2022) |
| Best at chasing 180+ | Gujarat Titans, 10 of 21 |
| Average first innings | 171 in 2022, 193 in 2026 |
| 200+ innings | 328 in total, 65 of them in 2026 |
| Most runs | V Kohli, 9,336 |
| Most wickets | YS Chahal, 233 |
| Super overs | 16 matches. Delhi won 4 of their 5 |
| Most-used umpires | S Ravi and AK Chaudhary, 131 matches each |
| Toss | The toss winner won 51% of matches |

The notebook also covers Orange and Purple Cap winners, champions by year, head-to-head records and player comparisons.

## Prediction

| | Before the match | During a chase |
|---|---|---|
| Features | Recent form, head-to-head, toss, batting or chasing | Runs left, balls left, wickets left, required run rate |
| Tested on | Each year from 2012 to 2026, trained on earlier years | 2023–2026, trained on 2008–2022 |
| Simple rule | 51.1% (pick the toss winner) | 73.5% (needs 8.5 an over or less) |
| Logistic Regression | **52.9%** | **79.0%** |
| Random Forest | 50.3% | 78.7% |

- **Before the match,** the result is close to a coin toss.
- **During a chase,** accuracy rises from about 66% in the first over to 93% in the last.

**Example:** with 90 needed from 60 balls, a team has a 64% chance with 8 wickets left, but only 18% with 4 wickets left.

## Limitations

The models do not know the playing XI, injuries, pitch or weather. Scoring keeps rising, so the chase model should be retrained every season.
