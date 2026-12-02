# SingaRoar System Spec

Exact architecture, data flow, API surface, frontend routing, and dataset schemas for the SingaRoar dashboard (Flask API + React UI) over Reddit posts from `r/singapore`. The live dataset is ~32k posts (31,957 posts / 20 topics / 31,957 emotion records at last verification), processed through TF-IDF clustering, BM25/TF-IDF search, and emotion classification pipelines.

Dependency versions live in [../tech/tech-stack.md](../tech/tech-stack.md); how the datasets are produced lives in [../workflows/data-pipeline-workflow.md](../workflows/data-pipeline-workflow.md).

> **History:** This spec was originally `backend/documentation.md` ("SG Sentiment Dashboard — Documentation"), written when the backend was a single 892-line `app.py`, the frontend lived in `dashboard/`, and data lived in `backend/data/`. It has been updated to the current modular layout; superseded details are kept under [Removed or renamed](#removed-or-renamed).

## Architecture overview

```text
data/processed/PostVault.csv + data/processed/stopword_lemmatized_posts_0_labels_w_emot.csv
        ↓
  backend/app.py  create_app()  (Flask)
  - backend/config.py resolves data/model paths from BASE_DIR
  - backend/services/{analytics,emotion,search}.py load data and models on startup
  - Computes all aggregations at startup (no per-request processing except search)
  - Exposes the REST endpoints listed below
        ↓
  /api/all (bulk fetch on load)
        ↓
  React (DataProvider context, frontend/src/data/api.jsx)
        ↓
  Pages consume data via useData() hook
```

The backend performs all heavy computation at startup and returns pre-computed results from memory. The frontend fetches everything in a single `/api/all` call and distributes it via React Context. The Vite dev server proxies all `/api/*` requests to `http://127.0.0.1:5000`, so no CORS configuration is needed during development.

## Backend

### Entry point and startup

`backend/app.py` exposes `create_app(post_vault_csv=None, emotion_csv=None)` (route handlers only); data loading and aggregation live in `backend/services/`. Running `backend/app.py` directly starts the dev server on `PORT` (default `5000`). On startup it:

1. Loads `data/processed/PostVault.csv` (`config.POST_VAULT_CSV`) via `services.analytics.load_posts`.
2. Loads `data/processed/stopword_lemmatized_posts_0_labels_w_emot.csv` (`config.EMOTION_CSV`) via `services.emotion.build_emotion_analytics`.
3. Deserializes three pre-trained models from `backend/models/` (override with `SINGAROAR_MODELS_DIR`) in `services.search.SearchEngine`:
   - `bm25_fulltext_model.joblib` — BM25 index over lemmatized full post text
   - `bm25_titles_model.joblib` — BM25 index over lemmatized post titles
   - `tfidf_posts_vectorizer.joblib` — fitted TF-IDF vectorizer (sklearn)
4. Computes all aggregations and keeps them in memory for the app instance.

### Topic clustering

Posts are pre-clustered into 20 groups via TF-IDF + K-Means (`tfidf_cluster` column). Each cluster is mapped to a human-readable Singapore-relevant label in `backend/config.py` (`CLUSTER_LABELS`, e.g. cluster 0 → "GE2025 & National Events", cluster 1 → "Daily Life & Culture"). Per-cluster data includes:

- Top keywords (derived from TF-IDF word scores)
- Representative posts (top 8 by score)
- Controversial posts (low upvote ratio + high comment count)
- Engagement statistics

### Emotion analysis

The emotion dataset provides 7-class predictions (`predicted_emotion`) for each post with per-class probability columns (`prob_anger`, `prob_disgust`, `prob_fear`, `prob_joy`, `prob_neutral`, `prob_sadness`, `prob_surprise`). `services/emotion.py` aggregates:

- Overall distribution and dominant emotion
- Monthly trends (share of each emotion per month)
- Breakdowns by day-of-week, hour, score bucket, and post flair
- Quantile engagement stats (p05, p25, median, p75, p95) per emotion
- Model confidence percentile distributions
- Top 8 sample posts per emotion
- Hour × day dominant-emotion heatmap (vectorized)
- Emotion probability correlation matrix

### Search

Three methods are exposed through `/api/search` (`services/search.py`):

- **`bm25`** — probabilistic term-frequency ranking. The query is tokenized to lowercase words, scored against the full-text BM25 model, then normalized by the maximum score.
- **`bm25_hybrid`** — title-boosted BM25: `0.6 × body score + 0.4 × title score` (each normalized), using both BM25 models.
- **`tfidf`** — cosine similarity using the pre-trained TF-IDF vectorizer; the query is transformed into the same vector space as the documents and ranked by cosine similarity.

All methods return up to `k` results (default 20, capped at 50) with title, text preview, relevance score (0–1), cluster label, and engagement metrics. An invalid `method`, a non-integer `k`, or `k < 1` returns a `400` JSON error.

### API endpoints

All endpoints are `GET`.

| Endpoint | Description |
|---|---|
| `/api/health` | Service status, loaded post count, and topic count |
| `/api/all` | Full dashboard payload in a single response (topics, timeline, emotion, engagement; used by frontend on load) |
| `/api/global-stats` | Total posts, avg/max score, avg comments, Singlish %, viral count, date range |
| `/api/topics` | List of all 20 topic clusters with metadata |
| `/api/topics/<id>` | Single topic: keywords, representative posts, controversial posts (`404` JSON if unknown) |
| `/api/landscape` | 2D coordinates for 2000 sampled posts (polar layout per cluster) |
| `/api/heatmap` | Post counts per hour × day-of-week cell (7 × 24) |
| `/api/monthly-trends` | Posts, avg score, avg comments, viral count per month |
| `/api/viral-posts` | Top 20 posts by score |
| `/api/controversial-posts` | Most controversial posts |
| `/api/dow-engagement` | Engagement aggregated by day of week |
| `/api/hour-distribution` | Post activity and engagement by hour (SGT) |
| `/api/score-buckets` | Distribution across viral/high/medium/low/negative |
| `/api/singlish-by-cluster` | Singlish usage percentage per cluster |
| `/api/engagement-scatter` | Sampled posts for score vs comments scatter plot |
| `/api/topic-colors` | Color palette for 20 topics |
| `/api/timeline` | Stacked area data (months × clusters), monthly volume and dominant-topic breakdowns |
| `/api/emotion` | All emotion analysis data (distributions, temporal trends, confidence, sample posts) |
| `/api/search?q=<query>&method=<bm25\|bm25_hybrid\|tfidf>&k=<n>` | Real-time document retrieval (see [Search](#search)) |
| `/api/search-results` | Pre-computed mock search results |

### Models directory

```text
backend/models/
├── bm25_fulltext_model.joblib    # BM25 index over lemmatized full text
├── bm25_titles_model.joblib      # BM25 index over lemmatized titles
└── tfidf_posts_vectorizer.joblib # Fitted TF-IDF vectorizer (sklearn)
```

## Frontend

### Directory structure

```text
frontend/src/
├── App.jsx             # Route definitions (React.lazy route splitting)
├── main.jsx            # React entry point
├── theme.js            # Chakra UI theme (colors, typography)
├── index.css, App.css  # Global CSS
├── components/
│   ├── Layout.jsx      # Page wrapper with gradient background + Navbar
│   ├── Navbar.jsx      # Sticky top nav
│   └── WordCloud.jsx   # Keyword word cloud (d3-cloud)
├── data/
│   └── api.jsx         # DataProvider context + useData() hook
└── pages/
    ├── TopicOverview.jsx     # Main dashboard
    ├── TopicDeepDive.jsx     # Single topic deep dive
    ├── Timeline.jsx          # Topic volume over time
    ├── EmotionAnalysis.jsx   # Emotion breakdown (largest page)
    ├── DocumentSearch.jsx    # BM25 / BM25 Hybrid / TF-IDF search interface
    └── Recommendations.jsx   # Seed-based recommendations from /api/search results
```

### Routing

```text
/                   → TopicOverview
/topics/:id         → TopicDeepDive
/timeline           → Timeline
/emotions           → EmotionAnalysis
/search             → DocumentSearch
/recommendations    → Recommendations
```

All routes are wrapped in `<Layout>`, which renders the Navbar and a responsive container.

### Data layer

`DataProvider` (in `data/api.jsx`) fetches `/api/all` once on mount and distributes the result via React Context. Every page calls `useData()` to access:

- `topics` — array of 20 topic objects
- `globalStats` — KPI numbers
- `emotions` — full emotion analysis payload
- `timeline` — monthly stacked data
- `heatmap`, `monthlyTrends`, `landscape`, etc.

`DocumentSearch` and `Recommendations` are the only pages that make additional API calls at runtime (one per query to `/api/search`).

### Pages

- **TopicOverview** — entry-point dashboard. Shows global KPIs (total posts, cluster count, viral posts, avg comments), a topic distribution pie chart, a ranked bar chart, an interactive word cloud, and an engagement scatter plot of score vs comments colored by cluster. Each topic has a card linking to its deep-dive page.
- **TopicDeepDive** — single-topic view at `/topics/:id`. Displays cluster metadata, top representative posts, controversial posts, and a topic-specific word cloud.
- **Timeline** — stacked area chart of post volume per month broken down by topic cluster, plus a monthly details table showing the dominant topic and per-cluster counts.
- **EmotionAnalysis** — the most comprehensive page. Covers emotion KPI cards and overall distribution (pie + bar); monthly emotion trends (stacked area); breakdowns by day-of-week, hour (24h SGT), score bucket, and post flair; engagement quantile plots per emotion (box-plot style with p05–p95); model confidence percentile distributions; sample posts per emotion; hour × day dominant emotion heatmap; and the emotion probability correlation matrix.
- **DocumentSearch** — text input and method toggle (BM25 / BM25 Hybrid / TF-IDF). Results show ranking position, relevance bar, title, text preview, cluster badge, and engagement metrics. Queries are sent to `/api/search` on form submission.
- **Recommendations** — fetches BM25 results (`/api/search?method=bm25&k=20`) for a query, then derives recommendations from a chosen seed post (optionally same-cluster only) in the browser; a dedicated `/api/recommend` endpoint is tracked in [../../TODO.md](../../TODO.md).

### Removed or renamed

Superseded by the November 2026 reorganization (kept for history):

- `dashboard/` → `frontend/`; `backend/data/` → `data/processed/`; monolithic `app.py` → `backend/app.py` + `backend/config.py` + `backend/services/`.
- `data/mockData.js` — fallback data for offline development (removed as dead code).
- `DataInsights.jsx` — supplementary analytics: hour × day-of-week activity heatmap, score bucket distribution, Singlish usage per cluster, and monthly engagement trends (removed; the endpoints still exist).
- `BM25DeepDive.jsx` / `MethodComparison.jsx` — informational pages explaining the BM25 algorithm and comparing it against TF-IDF cosine similarity (removed).

## Datasets

### `data/processed/PostVault.csv`

Main post dataset. Key columns:

| Column | Description |
|---|---|
| `title`, `content`, `fulltext` | Original post text |
| `score` | Reddit upvote score |
| `upvote_ratio` | Fraction of upvotes (0–1) |
| `num_comments` | Comment count |
| `created_utc` | Post timestamp (UTC) |
| `year`, `month`, `day_of_week`, `hour` | Temporal breakdowns |
| `score_bucket` | Categorical: viral / high / medium / low / negative |
| `word_count` | Word count of full text |
| `singlish_count` | Count of Singlish terms detected |
| `tfidf_cluster` | Cluster assignment (0–19) from TF-IDF K-Means |
| `lemmatized_full_text` | Preprocessed text used for search models |

Multiple text preprocessing variants are stored per post: `cleaned_*`, `singlish_normalized_*`, `english_converted_*`, `expanded_*`, `demojized_*`, `spellchecked_*`, `lemmatized_*`.

### `data/processed/stopword_lemmatized_posts_0_labels_w_emot.csv`

Extends PostVault with emotion predictions:

| Column | Description |
|---|---|
| `predicted_emotion` | Dominant predicted emotion (7 classes) |
| `prob_anger` | Probability score for anger |
| `prob_disgust` | Probability score for disgust |
| `prob_fear` | Probability score for fear |
| `prob_joy` | Probability score for joy |
| `prob_neutral` | Probability score for neutral |
| `prob_sadness` | Probability score for sadness |
| `prob_surprise` | Probability score for surprise |

Also includes additional Reddit metadata columns (author, flair, archived, etc.) not present in PostVault. `data/processed/stopword_lemmatized_posts_0.csv` is the same table before emotion labelling.
