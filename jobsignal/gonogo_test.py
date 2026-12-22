from dotenv import load_dotenv
from langchain_core.documents import Document
import pandas as pd
from db import engine
from sqlalchemy import text
from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()
scam_10 = """ select * 
    from jobs_test
    where verdict = 'scam' and source = 'emscad' 
    order by id asc
    Limit 10"""

legit_10 = """ select * 
    from jobs_test 
    where verdict = 'legit' and source = 'emscad' 
    order by id asc
    Limit 10"""

df_scam = pd.read_sql(text(scam_10),engine)
df_legit = pd.read_sql(text(legit_10),engine)
engine.dispose()  
test_df = pd.concat([df_scam,df_legit],ignore_index= True)

folder = Path(__file__).parent
chroma_path = folder/"chroma_db"

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name= "gonogo",
    embedding_function= embeddings,
    persist_directory= chroma_path )

total_matches = 0
scam_matches = 0
legit_matches = 0
for test_doc in test_df.itertuples(index= False):
    results = vector_store.similarity_search_with_score(test_doc.message,k=3)

    for retrieved_doc,score in results:
        if retrieved_doc.metadata["verdict"] == test_doc.verdict:
            total_matches += 1
            if test_doc.verdict == 'scam':
                scam_matches+=1
            else:
                legit_matches+=1
print(total_matches)
match_rate = (total_matches / (len(test_df) * 3)) * 100
print(f"Match_rate :{match_rate:.1f}%")
scam_rate = scam_matches/(len(df_scam) * 3) * 100
print(f"Scam_rate :{scam_rate:.1f}%")
legit_rate = legit_matches / (len(df_legit)*3) * 100
print(f"Legit_rate :{legit_rate:.1f}%")