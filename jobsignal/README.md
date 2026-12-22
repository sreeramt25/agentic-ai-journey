# JobSignal

A source-aware RAG system that investigates recruitment messages for scam warning signs and shows how reliable its evidence is.

Paste a job post, recruiter email or WhatsApp message. JobSignal finds similar labelled examples, then writes a report with warning signs, evidence, verification steps and an honest uncertainty note. It reports **signs, not verdicts**: it never says a company is fraudulent.

> Status: **P2 (RAG core) complete.** Runs from the terminal. Agent, inbox triage and web app are planned (see Roadmap).

---

## Example

Input:

```
Congratulations! You are selected for Data Analyst role. Pay Rs 1500 registration fee on WhatsApp to confirm your joining.
```

Output (shortened):

```
[log] seconds=8.32 input_tokens=852 output_tokens=391 evidence=5

Risk level: High risk signals

Warning signs:
- The message demands an upfront payment: "Pay Rs 1500 registration fee". This matches the upfront-fee pattern in evidence items [1]-[5].
- It requests payment through an informal channel: "on WhatsApp".
- It claims selection immediately ("You are selected") but gives no employer name, interview details or official email.

Similar examples: 5 scam, 0 legit, all involving upfront-fee requests: [1]-[5].

What to verify:
1. Do not pay or share financial/identity details until the employer and role are verified.
2. Contact the company's HR through its official careers page, not the WhatsApp number.
...

Uncertainty: All evidence items are synthetic examples, so they indicate a matching warning pattern rather than proving what happened here. No real job post was matched.
```

An unrelated question ("Who won the cricket world cup in 2011?") returns `No sufficiently similar examples were found in the library.` with no chat-model call.

---

## Why I built this

Early in my job search, I got a call about a Data Analyst role at a well-known consulting firm. At the end of the call, they asked me to pay a ₹1,000 registration fee, so I hung up.

The next one was harder to spot. The email came from an address that looked completely genuine, I attended an "interview", and they asked me to pay for a course I had to complete before joining. It looked legitimate, so I paid. It was a scam, and I lost thousands of rupees. I filed a police complaint, but I never got the money back.

Since then I keep receiving similar messages: "work from home, ₹25,000 per month", or replies to job applications that offer to sell fake experience letters (₹8,000 for one year, ₹20,000 for three years).

I built JobSignal because a convincing message can fool careful people. Instead of a "real or fake" score, it explains which warning signs a message shows, what evidence supports them, and what to verify before paying anything.

---

## How it works

```
                 ┌──────────────────────── build once ────────────────────────┐
JobKavach JSONL ─► pandas ─► PostgreSQL (jobs_library, jobs_test) ─► SQL analysis
                                   │
                                   └─► 6,420 Documents + metadata ─► Chroma (jobsignal_library)
                 └────────────────────────────────────────────────────────────┘

User message ─► embed + search top 5 ─► keep distance <= 1.2
                                           │
                       none left? ─────────┴──► "No sufficiently similar examples" (no chat call)
                                           │
                       label each item (real EMSCAD post / synthetic Indian example,
                       verdict, scam_type, distance)
                                           │
                       prompt (rules + <message> + <evidence>) ─► gpt-5.6-luna ─► report + evidence ids
```

| Component | Tool |
|---|---|
| Data loading and analysis | pandas, PostgreSQL (SQLAlchemy + psycopg) |
| Embeddings | OpenAI `text-embedding-3-small` |
| Vector store | Chroma (persistent, local) |
| Prompt and chain | LangChain (`ChatPromptTemplate`, `ChatOpenAI`) |
| Report model | OpenAI `gpt-5.6-luna` |

---

## Data

Dataset: [JobKavach: India Job & Task Scam Dataset](https://www.kaggle.com/datasets/jsrujanvishwakarma/jobkavach-india-job-scams) (Kaggle). The data is **not** included in this repo; download it into `jobsignal/data/`.

| Source | Library (`train_raw.jsonl`) | Test (`test.jsonl`) | Notes |
|---|---|---|---|
| EMSCAD | 2,490 (1,700 legit / 790 scam) | 150 (100 / 50) | Real job postings, mostly US, 2012-2014 |
| Synthetic India | 3,930 (1,680 legit / 1,700 scam / 550 suspicious) | 266 (96 / 120 / 50) | Template-generated, ~30% Hinglish, 27 archetypes |
| Curated | - | 32 (14 / 14 / 4) | Hand-written by the dataset author |

- **Library** (stored in Chroma) = `train_raw.jsonl`, 6,420 messages.
- **Test** (only used to ask questions, never stored) = `test.jsonl`, 448 messages.
- The test set holds out the last template of each synthetic archetype, so test messages never share a template with the library (no template leakage).
- Labels describe **message-level warning signs**, not company verification.

---

## What the SQL analysis showed

| Channel | Messages | Scam % |
|---|---|---|
| SMS | 662 | 77.2 |
| Telegram | 177 | 70.1 |
| Instagram DM | 225 | 66.7 |
| WhatsApp | 1,116 | 54.2 |
| Job portal posting | 2,695 | 29.3 |
| Email | 948 | 28.2 |
| LinkedIn message | 477 | 9.0 |
| Naukri message | 120 | **0.0** |

Findings that shaped the design:

- **Channel almost gives away the label** in this dataset. "Naukri message = 0% scam" is an artifact of how the synthetic data was generated, and it contradicts my own experience. JobSignal therefore judges the **message content**, not the channel.
- **The data is rebalanced.** EMSCAD scams are ~32% of the library here vs ~4.8% in the original EMSCAD. "Many similar scams found" does not mean scams are that common.
- **61% of the library is synthetic**, so every evidence item is labelled with its type, and the report must say when all evidence is synthetic.
- Some scam types are 100% scam **by construction** (legit messages always have `scam_type = none`), so those rates describe the labelling, not the job market.
- Risk scores are consistent with labels: legit 10.5, suspicious 55.2, scam 86.6 (average).

---

## Evaluation

For each of the 448 test messages, I searched the library (k = 5, no cutoff) and measured:

- **Verdict match**: share of the 5 results with the same verdict (random ≈ 50%).
- **Recall@5**: was at least one result of the same `scam_type` in the top 5?
- **MRR**: 1 / position of the first result with the same `scam_type`, averaged.

### By source

| Source | Rows | Verdict match | Recall@5 | MRR |
|---|---|---|---|---|
| EMSCAD (real) | 150 | **87.5%** | 100% | 0.95 |
| Synthetic India (unseen templates) | 266 | **69.4%** | 80.8% | 0.74 |
| Curated | 32 | 93.8% | 100% | 0.89 |
| Overall | 448 | 77.2% | 88.6% | 0.82 |

### By verdict

| Verdict | Verdict match | Recall@5 | MRR |
|---|---|---|---|
| Legit | 90.0% | 100% | 0.95 |
| Scam | 70.1% | 75.0% | 0.69 |
| Suspicious | 51.5% | 90.7% | 0.75 |

How to read this:

- On **real** EMSCAD posts, retrieval returns posts with the same verdict 87.5% of the time.
- EMSCAD Recall@5 = 100% is **too easy**: EMSCAD has only two scam types, so verdict match is the meaningful number there.
- **Synthetic** is the hardest and most honest test, because its templates are never seen in the library.
- **Curated** scores highest but has only 32 rows and shares an author with the synthetic data, so I don't draw strong conclusions from it.
- **Suspicious** messages sit between scam and legit (51.5% verdict match), but the same scam type is still found 90.7% of the time: the pattern is right, the severity is fuzzy. This is why JobSignal reports signs instead of verdicts.

An earlier go/no-go check on 20 EMSCAD test posts (verdict match 75%; scam 80%, legit 70%) was used to decide whether to continue the project.

Full per-message results: `results/eval_results.csv`.

---

## Cost and latency

| Item | Value |
|---|---|
| Building the library (6,420 messages, ~1.08M tokens) | ~$0.02, one time |
| One report | ~852 input + ~391 output tokens, ~8.3 s |
| Cost per report | ~$0.0006 (gpt-5.6-luna at $0.20 / $1.20 per 1M input/output tokens, Dec 2026) |
| Unrelated question | 1 embedding call, no chat call |

The 5 evidence messages make up most of the input tokens, so `k` directly controls cost.

---

## Design decisions

- **Signs, not verdicts.** Neighbour verdicts are not reliable enough (especially for suspicious messages) to call a message a scam.
- **Evidence provenance.** Every evidence item says whether it is a real job post (EMSCAD) or a synthetic Indian example. Synthetic examples show patterns, not proof.
- **Distance cutoff 1.2, set by inspection.** Relevant matches (both scam and legit) fell at 0.66-0.78; an unrelated cricket question fell at 1.65-1.69. Distance measures how close the examples are, not how scammy a message is.
- **No evidence, no chat call.** If nothing passes the cutoff, JobSignal says so instead of writing a report from random examples.
- **Untrusted input in tags.** The user's message and the evidence go inside `<message>` and `<evidence>` tags and are treated as data, not instructions (prompt-injection protection; this reduces the risk, it doesn't remove it).
- **English output.** Reports are always in English, even for Hindi or Hinglish input; quotes keep the original words.
- **Error handling.** API failures return a clear message in the same `(report, ids)` shape; tested by forcing a wrong model name.
- **Idempotent build.** The library build checks the stored count and skips if already built, and uses fixed ids so re-runs don't duplicate.

---

## Where it fails

- **Only tested on dataset messages.** JobSignal has not yet been tested on real Naukri scam messages, even though the dataset labels all Naukri messages as legit.
- **Most evidence is synthetic.** Template text is less varied than real scams; real evidence (EMSCAD) is mostly US and from 2012-2014.
- **Suspicious messages are hard** (51.5% verdict match), and **1 in 4 scam messages** had no example of the same scam type in the top 5.
- **Repetitive evidence.** Several retrieved examples can come from the same template. MMR (Maximal Marginal Relevance) could add variety; not yet tested.
- **The cutoff was chosen from three test messages**, not tuned on the full test set.
- **Long messages appear to be cut at ~2,000 characters** in the dataset (max length 2,001), so long postings may lose their endings.
- **Reports vary between runs** (the model runs at temperature 1), so evaluation measures retrieval, not report wording.
- **No language detection yet**, so English and Hinglish results are not reported separately.

---

## Related work

JobSignal is not the first fake-job detector. Similar projects:

- [Fake Job Detector India](https://fake-job-detector-np6q.onrender.com/): Random Forest on EMSCAD + Naukri postings with India-specific rules. Reports 99.67% accuracy but a fake-class F1 of 0.7789, a reminder that accuracy is misleading on imbalanced data.
- [FraudGuard](https://aditsawhney.github.io/FraudGuard/): TF-IDF + 15 India-specific regex features with logistic regression.
- [Fake Job Detector (Devpost)](https://devpost.com/software/fake-job-detector): Streamlit app with LLM analysis and a scam risk score.
- [Job Posting Red Flag Analyzer (AWS Builder Center)](https://builder.aws.com/content/3Ja9ZPDgcrDb2CfComGrokXJJQz/job-posting-red-flag-analyzer-job-posting-red-flag-analyzer): warning signs, explanations and verification steps.

What JobSignal focuses on: labelling **where each piece of evidence comes from**, a leakage-free retrieval evaluation reported per source and per verdict, and saying clearly when the evidence is weak.

---

## Project structure

```
jobsignal/
├── db.py                 # SQLAlchemy engine from .env
├── explore.py            # first look at the data with pandas
├── load_data.py          # JSONL -> PostgreSQL (jobs_library, jobs_test)
├── analysis.py           # SQL analysis (source, channel, scam type, risk score)
├── gonogo.py             # 200-post test collection
├── gonogo_test.py        # go/no-go retrieval check
├── estimate_cost.py      # embedding cost estimate
├── build_library.py      # 6,420 messages -> Chroma, in batches of 200
├── report.py             # retrieve -> labelled evidence -> report
├── evaluate.py           # verdict match, Recall@5, MRR on 448 test messages
├── analyze_eval.py       # results by verdict
├── results/eval_results.csv
├── data/                 # dataset (not in git)
└── chroma_db/            # vector store (not in git)
```

---

## How to run

1. Install packages in a virtual environment:
   ```
   pip install pandas python-dotenv sqlalchemy "psycopg[binary]" langchain-openai langchain-chroma
   ```
2. Create a PostgreSQL database called `jobsignal`.
3. Add to `.env` (never commit this file):
   ```
   OPENAI_API_KEY=...
   PG_USER=...
   PG_PASSWORD=...
   PG_HOST=localhost
   PG_PORT=5432
   PG_DB=jobsignal
   ```
4. Download the JobKavach dataset into `jobsignal/data/`.
5. Run, from the project root:
   ```
   python jobsignal/load_data.py
   python jobsignal/build_library.py
   python jobsignal/report.py
   python jobsignal/evaluate.py
   ```

---

## Roadmap

- **P3: Checker agent** (LangGraph): extract details with structured outputs, and use tools such as similar-example search, scam statistics from PostgreSQL and an email-domain check.
- **P4: Inbox triage**: check several messages with human approval before acting.
- **P5: Web app**: Streamlit demo, Docker, deployment, tests.
- Later: test on real Naukri scam messages, MMR for evidence variety, English vs Hinglish evaluation, a reply-language option.

---

## Credits

- EMSCAD portion: CC0. Vidros, S., Kolias, C., Kambourakis, G. and Akoglu, L. (2017), *Automatic Detection of Online Recruitment Frauds*.
- Synthetic and curated portions of JobKavach: CC BY 4.0, by J Srujan Vishwakarma.