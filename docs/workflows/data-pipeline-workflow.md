# Data Pipeline Workflow

Reproduce SingaRoar's datasets and retrieval models from raw Reddit data, end to end. Large raw intermediate files are excluded from Git (see `.gitignore`); only `data/processed/` CSVs, `data/dictionaries/` lexicons, and `backend/models/*.joblib` are committed. Output schemas are defined in [../specs/system-spec.md](../specs/system-spec.md#datasets).

## 1. Scrape data

**Historical scraping (Arctic Shift API):**

```bash
python3 scripts/scrape.py --subreddit singapore --year 2025
```

**Incremental scraping (PRAW):** create a `.env` file in the project root (never committed) with `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, and `REDDIT_USER_AGENT`, then run:

```bash
python3 scripts/scrape_incremental.py --subreddit singapore --limit 1000
```

## 2. Run the multi-stage processing

Run the notebooks in order; [`notebooks/README.md`](../../notebooks/README.md) is the stage-by-stage index. Notebooks auto-detect the repo root (`data/processed/`, `data/dictionaries/`, `backend/models/`) and guard Colab `drive.mount` so they also run locally.

1. **Cleaning & Linguistic Tagging** (`Stage 1–2`): Bot/duplicate/URL removal, POS & NER tagging.
2. **Singlish & Text Normalization** (`Stage 3–5`): Singlish standardization, dictionary-based Singlish-to-English conversion (`singlish_count`), slang expansion, stopword removal, and lemmatization.
3. **Indexing & Emotion Inference** (`Stage 6`, `scripts/emotion_inference.py`, `Appendix 1`): TF-IDF, BM25, Sentence-BERT representations, inverted index, and transformer-based emotion classification. Stage 7 is the script, not a notebook; summarize with `scripts/plot_emotion_summary.py` (figures go to `outputs/emotion_plots/`) and browse with `streamlit/dashboard.py`.
4. **Clustering & Document Search** (`Stage 8–9`): SVD + Silhouette-guided K-means clustering, t-SNE visualization, and document search with heuristic ranking rules.

## 3. Verify

- Strip oversized embedded outputs before committing notebooks (Stage 8 once grew to ~19 MB from embedded PNGs).
- If `backend/models/*.joblib` were rebuilt, run `make test`; `test_live_app_loads_without_sklearn_warning` fails if the pickled TF-IDF model mismatches the installed scikit-learn version.
- Run `make dev` and spot-check the dashboard against the new data.
