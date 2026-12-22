from db import engine
from sqlalchemy import text
import pandas as pd

sql = "SELECT COUNT(*) AS n, SUM(LENGTH(message)) AS chars , MAX(LENGTH(message)) as max_chars FROM jobs_library"

df_sql = pd.read_sql(text(sql),engine)
engine.dispose()

total_rows = df_sql["n"].iloc[0]
total_chars = df_sql["chars"].iloc[0]
max_chars = df_sql["max_chars"].iloc[0]
tokens = total_chars/4
cost = tokens/1000000* 0.02

print(f' total_rows = {total_rows}')
print(f'Max_characters = {max_chars}')
print(f'Tokens = {tokens:,.0f}')
print(f'Cost = ${cost:.4f}')