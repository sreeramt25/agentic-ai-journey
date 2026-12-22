from dotenv import load_dotenv
from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from db import engine
from sqlalchemy import text
import pandas as pd

load_dotenv()

folder = Path(__file__).parent
chroma_path = folder/"chroma_db"

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = Chroma(
    collection_name= "jobsignal_library",
    embedding_function= embeddings,
    persist_directory= chroma_path )

df_test = pd.read_sql(text("SELECT * FROM jobs_test ORDER BY id "),engine).head(None)
engine.dispose()
rows = []
for row in df_test.itertuples(index= False):
    verdict_count=0
    hit = 0
    rr = 0
    
    for pos,(doc, dis) in enumerate(vector_store.similarity_search_with_score(row.message,k=5), start= 1):
        if doc.metadata["verdict"] == row.verdict:
            verdict_count += 1
        if doc.metadata["scam_type"] == row.scam_type and hit == 0:
            hit = 1
            rr = 1/ pos
    verdict_match = verdict_count / 5
    rows.append({"id": row.id,"source": row.source,"verdict": row.verdict,"scam_type": row.scam_type,"verdict_match": verdict_match,"hit": hit,
                 "rr": rr
})

final = pd.DataFrame(rows)

source_metrics = final.groupby("source")[["verdict_match", "hit", "rr"]].mean()

print("Metrics per source:")
print(source_metrics)
print("Overall mean")
print(final['verdict_match'].mean())
print(final['hit'].mean())
print(final['rr'].mean())

results_dir = folder / "results"
results_dir.mkdir(exist_ok=True)
final.to_csv(results_dir / "eval_results.csv", index=False)