"""Turn the Cricsheet IPL download into the two tables the notebook uses.

1. Download ipl_csv2.zip from https://cricsheet.org/downloads/ and unzip it.
2. Run: python prepare_data.py path/to/unzipped/folder

The tables are already in data/, so this is only needed to refresh them.
"""
import csv
import shutil
import sys
from pathlib import Path

import pandas as pd

COLUMNS = ["match_id", "season", "date", "city", "venue", "team1", "team2",
           "toss_winner", "toss_decision", "winner", "winner_runs", "winner_wickets",
           "outcome", "eliminator", "target_runs", "target_balls", "player_of_match", "umpire1", "umpire2"]


def read_match(path):
    """Read one <match_id>_info.csv file into a dictionary."""
    info = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.reader(f):
            if row[0] == "info":
                info.setdefault(row[1], []).append(row[-1])
    match = {name: values[0] for name, values in info.items()}
    match["match_id"] = path.name.split("_")[0]
    if "target_overs" in match:    # 9.2 overs means 9 overs and 2 balls
        overs, _, extra_balls = match["target_overs"].partition(".")
        match["target_balls"] = int(overs) * 6 + int(extra_balls or 0)
    match["team1"], match["team2"] = info["team"]
    match["umpire1"], match["umpire2"] = (info.get("umpire", []) + [None, None])[:2]
    return match


if __name__ == "__main__":
    source = Path(sys.argv[1])
    data = Path(__file__).parent / "data"
    data.mkdir(exist_ok=True)

    matches = pd.DataFrame([read_match(p) for p in source.glob("*_info.csv")])
    matches = matches.reindex(columns=COLUMNS).sort_values(["date", "match_id"])
    matches.to_csv(data / "matches.csv", index=False)

    balls = pd.read_csv(source / "all_matches.csv", low_memory=False)
    balls.to_csv(data / "deliveries.csv.gz", index=False)
    shutil.copy(source / "LICENSE.txt", data / "LICENSE.txt")
    print(len(matches), "matches and", len(balls), "balls saved")
