import pandas as pd
from pathlib import Path
from db import engine
import json
from sqlalchemy import text

folder = Path(__file__).parent
Trainpath = folder/"data"/"train_raw.jsonl"
TestPath = folder/"data"/"test.jsonl"

Library = pd.read_json(Trainpath, lines= True)
Test = pd.read_json(TestPath, lines= True)

Test = Test.drop(columns="prompt")

Library["red_flags"] = Library["red_flags"].apply(json.dumps)
Test["red_flags"] = Test["red_flags"].apply(json.dumps)

Library.to_sql("jobs_library", engine, if_exists= "replace", index= False)
Test.to_sql("jobs_test", engine, if_exists= "replace", index= False)

with engine.connect() as conn:
    count_library = conn.execute(text("Select count(*) from jobs_library")).scalar_one()
    count_test = conn.execute(text("Select count(*) from jobs_test")).scalar_one()
print(count_library)
print(count_test)
engine.dispose()    