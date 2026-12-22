import pandas as pd
from sqlalchemy import text
from db import engine

by_source = """
SELECT source,count(*) as n,
       ROUND(100.0 * AVG(CASE WHEN verdict = 'scam' THEN 1 ELSE 0 END), 1) AS scam_pct
FROM jobs_library
GROUP BY source
ORDER BY n DESC
"""
print(pd.read_sql(text(by_source),engine))
print(100*'-')

by_channel = """Select channel, COUNT(*) as n,
        ROUND(100.0 * AVG(CASE when verdict = 'scam' Then 1 else 0 end),1) AS SCAM_pct
    FROM jobs_library
    GROUP BY channel
    ORDER BY SCAM_pct desc """
print(pd.read_sql(text(by_channel),engine))
print(100*'-')

scam_types = """
SELECT scam_type,count(*) as n,
       ROUND(100.0 * AVG(CASE WHEN verdict = 'scam' THEN 1 ELSE 0 END), 1) AS SCAM_pct
FROM jobs_library
where scam_type != 'none'
GROUP BY scam_type
ORDER BY n desc """
print(pd.read_sql(text(scam_types),engine))
print(100*'-')

risk_score = """
SELECT verdict,ROUND(avg(risk_score),1) AS avg_risk
FROM jobs_library
GROUP BY verdict
 """
print(pd.read_sql(text(risk_score),engine))
print(100*'-')
engine.dispose() 