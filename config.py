import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models" / "saved_models"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if not exist
MODELS_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Model files
DECISION_TREE_MODEL = MODELS_DIR / "decision_tree_model.joblib"
SVM_MODEL = MODELS_DIR / "svm_model.joblib"
TFIDF_VECTORIZER = MODELS_DIR / "tfidf_vectorizer.joblib"
PERFORMANCE_METRICS = MODELS_DIR / "performance_metrics.json"

# YouTube API
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "YOUR_API_KEY_HERE")

# GUI Settings
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
CHAT_UPDATE_INTERVAL = 2000  # ms

# Emotion colors for visualization
EMOTION_COLORS = {
    "joy": "#FFD700",      # Gold
    "love": "#FF69B4",     # Hot Pink
    "anger": "#DC143C",    # Crimson
    "fear": "#4B0082",     # Indigo
    "neutral": "#A9A9A9"   # Dark Gray
}

# Emotions mapping from sentiment
SENTIMENT_TO_EMOTION = {
    "positive": ["joy", "love"],
    "negative": ["anger", "fear"],
    "neutral": ["neutral"]
}
