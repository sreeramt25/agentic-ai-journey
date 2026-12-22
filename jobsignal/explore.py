import pandas as pd

Train = pd.read_json("jobsignal/data/train_raw.jsonl", lines= True)
Test = pd.read_json("jobsignal/data/test.jsonl", lines= True)

print(pd.crosstab(Train['source'],Train['verdict']))
print(pd.crosstab(Test['source'],Test['verdict'],margins= True))
