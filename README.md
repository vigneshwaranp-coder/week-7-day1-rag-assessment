# Week 7 Day 1 — RAG (Retrieval-Augmented Generation)

Tasks:
- Week 7 Day 1 First Half — Task 1: Why RAG
- Week 7 Day 1 First Half — Task 2: Indexing Pipeline
- Week 7 Day 1 Second Half — Task 1: Query Pipeline
- Week 7 Day 1 Second Half — Task 2: Context Token Budget

Install dependencies with `pip install -r requirements.txt`, then open `Week7_Day1_RAG_Assessment.ipynb` and run all cells. The indexer uses PDF, DOCX and TXT files, 450-token chunks and 75-token overlap, Sentence Transformers and Qdrant.

Set `OPENAI_API_KEY` as an environment variable for actual LLM calls. Without a key, LLM calls are marked not run and offline extractive demonstrations are labelled. Never commit `.env` or API keys.
