"""Unit and integration tests for the SingaRoar Flask API and backend services."""

from __future__ import annotations

import csv
import sys
import warnings
from pathlib import Path

import joblib
import pytest
from rank_bm25 import BM25Okapi
from sklearn.exceptions import InconsistentVersionWarning
from sklearn.feature_extraction.text import TfidfVectorizer

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app import create_app
from config import EMOTION_CSV, MODELS_DIR, POST_VAULT_CSV
from services.analytics import build_post_analytics
from services.emotion import build_emotion_analytics
from services.search import SearchEngine


# ---------------------------------------------------------------------------
# Synthetic fixtures (fast unit tests)
# ---------------------------------------------------------------------------

SAMPLE_POSTS = [
    {
        "title": "MRT breakdown on East West Line during morning peak",
        "lemmatized_full_text": "mrt breakdown east west line morning peak delay train commute",
        "tfidf_cluster": "19",
        "score": "420",
        "num_comments": "135",
        "singlish_count": "2",
        "word_count": "45",
        "upvote_ratio": "0.94",
        "hour": "8",
        "day_of_week": "Monday",
        "score_bucket": "viral",
        "year": "2025",
        "month": "3",
        "link_flair_text": "News",
    },
    {
        "title": "BTO HDB flat application advice for young couples",
        "lemmatized_full_text": "bto hdb flat application advice young couple housing grant",
        "tfidf_cluster": "13",
        "score": "85",
        "num_comments": "62",
        "singlish_count": "1",
        "word_count": "120",
        "upvote_ratio": "0.88",
        "hour": "14",
        "day_of_week": "Wednesday",
        "score_bucket": "high",
        "year": "2025",
        "month": "4",
        "link_flair_text": "Discussion",
    },
    {
        "title": "Best chicken rice hawker stalls in Singapore",
        "lemmatized_full_text": "best chicken rice hawker stall singapore food recommendation",
        "tfidf_cluster": "12",
        "score": "15",
        "num_comments": "28",
        "singlish_count": "0",
        "word_count": "30",
        "upvote_ratio": "0.72",
        "hour": "19",
        "day_of_week": "Friday",
        "score_bucket": "medium",
        "year": "2025",
        "month": "4",
        "link_flair_text": "Food",
    },
]

SAMPLE_EMOTIONS = [
    {
        "title": SAMPLE_POSTS[0]["title"],
        "selftext": "Morning train delay on East West Line caused huge crowds.",
        "predicted_emotion": "anger",
        "year": 2025,
        "month": 3,
        "day_of_week": "Monday",
        "hour": 8,
        "score": 420,
        "num_comments": 135,
        "upvote_ratio": 0.94,
        "score_bucket": "viral",
        "link_flair_text": "News",
        "prob_anger": 0.82,
        "prob_disgust": 0.05,
        "prob_fear": 0.03,
        "prob_joy": 0.01,
        "prob_neutral": 0.04,
        "prob_sadness": 0.03,
        "prob_surprise": 0.02,
    },
    {
        "title": SAMPLE_POSTS[1]["title"],
        "selftext": "Looking for tips on choosing a BTO location and housing grants.",
        "predicted_emotion": "neutral",
        "year": 2025,
        "month": 4,
        "day_of_week": "Wednesday",
        "hour": 14,
        "score": 85,
        "num_comments": 62,
        "upvote_ratio": 0.88,
        "score_bucket": "high",
        "link_flair_text": "Discussion",
        "prob_anger": 0.02,
        "prob_disgust": 0.01,
        "prob_fear": 0.05,
        "prob_joy": 0.10,
        "prob_neutral": 0.75,
        "prob_sadness": 0.04,
        "prob_surprise": 0.03,
    },
    {
        "title": SAMPLE_POSTS[2]["title"],
        "selftext": "Finally tried the famous Maxwell hawker chicken rice and loved it!",
        "predicted_emotion": "joy",
        "year": 2025,
        "month": 4,
        "day_of_week": "Friday",
        "hour": 19,
        "score": 15,
        "num_comments": 28,
        "upvote_ratio": 0.72,
        "score_bucket": "medium",
        "link_flair_text": "Food",
        "prob_anger": 0.01,
        "prob_disgust": 0.01,
        "prob_fear": 0.01,
        "prob_joy": 0.88,
        "prob_neutral": 0.05,
        "prob_sadness": 0.02,
        "prob_surprise": 0.02,
    },
]


@pytest.fixture()
def synthetic_env(tmp_path: Path):
    """Build tiny CSVs and serialized search models in a temporary directory."""
    post_csv = tmp_path / "PostVault.csv"
    with open(post_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(SAMPLE_POSTS[0].keys()))
        writer.writeheader()
        writer.writerows(SAMPLE_POSTS)

    emot_csv = tmp_path / "emotions.csv"
    with open(emot_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(SAMPLE_EMOTIONS[0].keys()))
        writer.writeheader()
        writer.writerows(SAMPLE_EMOTIONS)

    models_dir = tmp_path / "models"
    models_dir.mkdir()
    fulltext_tokens = [p["lemmatized_full_text"].split() for p in SAMPLE_POSTS]
    title_tokens = [p["title"].lower().split() for p in SAMPLE_POSTS]
    joblib.dump(BM25Okapi(fulltext_tokens), models_dir / "bm25_fulltext_model.joblib")
    joblib.dump(BM25Okapi(title_tokens), models_dir / "bm25_titles_model.joblib")
    vec = TfidfVectorizer(stop_words="english")
    vec.fit([p["lemmatized_full_text"] for p in SAMPLE_POSTS])
    joblib.dump(vec, models_dir / "tfidf_posts_vectorizer.joblib")

    return post_csv, emot_csv, models_dir


@pytest.fixture()
def synthetic_client(synthetic_env):
    post_csv, emot_csv, models_dir = synthetic_env
    app = create_app(post_vault_csv=post_csv, emotion_csv=emot_csv, models_dir=models_dir)
    app.config["TESTING"] = True
    return app.test_client()


# ---------------------------------------------------------------------------
# Service unit tests
# ---------------------------------------------------------------------------

def test_build_post_analytics_structure():
    analytics = build_post_analytics(SAMPLE_POSTS)
    assert analytics["global_stats"]["totalPosts"] == 3
    assert analytics["global_stats"]["maxScore"] == 420
    assert analytics["global_stats"]["tfidfClusters"] == 3
    assert len(analytics["topics"]) == 3
    assert len(analytics["timeline_data"]["stacked"]) == 2
    assert len(analytics["timeline_data"]["details"]) == 2
    assert len(analytics["viral_posts"]) > 0


def test_build_emotion_analytics_structure(synthetic_env):
    _, emot_csv, _ = synthetic_env
    data = build_emotion_analytics(emot_csv)
    assert data["stats"]["totalPosts"] == 3
    assert data["stats"]["monthsCovered"] == 2
    assert len(data["distribution"]) == 3
    assert len(data["monthlyTrends"]) == 2


def test_search_engine_all_methods(synthetic_env):
    _, _, models_dir = synthetic_env
    engine = SearchEngine(SAMPLE_POSTS, models_dir)

    assert engine.search("   ") == []
    assert engine.search("mrt", method="unknown") == engine.search("mrt")
    assert engine.search("mrt", method="TFIDF") == engine.search("mrt", method="tfidf")

    assert SearchEngine.methods == {"bm25", "bm25_hybrid", "tfidf"}
    for method in SearchEngine.methods:
        results = engine.search("mrt breakdown", method=method, top_k=5)
        assert len(results) >= 1
        assert "MRT" in results[0]["title"]
        assert 0.0 < results[0]["relevanceScore"] <= 1.0


# ---------------------------------------------------------------------------
# Flask endpoint tests (synthetic)
# ---------------------------------------------------------------------------

def test_health_and_all_endpoints(synthetic_client):
    res = synthetic_client.get("/api/health")
    assert res.status_code == 200
    body = res.get_json()
    assert body["status"] == "ok"
    assert body["posts"] == 3
    assert body["topics"] == 3

    res_all = synthetic_client.get("/api/all")
    assert res_all.status_code == 200
    payload = res_all.get_json()
    for key in ("globalStats", "topics", "timelineData", "emotionData", "TOPIC_COLORS"):
        assert key in payload


def test_topic_detail_found_and_not_found(synthetic_client):
    assert synthetic_client.get("/api/topics/19").status_code == 200
    assert synthetic_client.get("/api/topics/999").status_code == 404


def test_search_validation_and_methods(synthetic_client):
    for method in SearchEngine.methods:
        res = synthetic_client.get(f"/api/search?q=chicken+rice&method={method}&k=5")
        assert res.status_code == 200
        assert len(res.get_json()) >= 1

    assert synthetic_client.get("/api/search?q=mrt&k=notanint").status_code == 400
    assert synthetic_client.get("/api/search?q=mrt&k=0").status_code == 400
    assert synthetic_client.get("/api/search?q=mrt&method=unknown").status_code == 400


# ---------------------------------------------------------------------------
# Live dataset integration test
# ---------------------------------------------------------------------------

@pytest.mark.skipif(
    not (POST_VAULT_CSV.exists() and EMOTION_CSV.exists() and MODELS_DIR.exists()),
    reason="Production dataset or models not present",
)
def test_live_app_loads_without_sklearn_warning():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", InconsistentVersionWarning)
        app = create_app()
        client = app.test_client()

        health = client.get("/api/health").get_json()
        assert health["posts"] == 31957
        assert health["topics"] == 20

        for method in SearchEngine.methods:
            res = client.get(f"/api/search?q=mrt+delay&method={method}&k=5")
            assert res.status_code == 200
            assert len(res.get_json()) == 5

    version_warnings = [w for w in caught if issubclass(w.category, InconsistentVersionWarning)]
    assert version_warnings == [], f"Unexpected sklearn version warnings: {version_warnings}"
