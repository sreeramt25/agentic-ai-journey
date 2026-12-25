import pandas as pd
from db import engine


df = pd.read_sql("SELECT DISTINCT scam_type FROM jobs_library WHERE scam_type IS NOT NULL", engine)
print(df)