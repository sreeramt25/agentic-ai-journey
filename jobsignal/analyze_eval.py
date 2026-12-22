import pandas as pd
from pathlib import Path

final = pd.read_csv(Path(__file__).parent / "results" / "eval_results.csv")

verdict_metrics = final.groupby("verdict")[["verdict_match", "hit", "rr"]].mean()

print("Metrics by verdict:")
print(verdict_metrics)