"""Method 2: a model that learns from the labelled reviews."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


def train(texts, labels):
    """Turn text into numbers (pieces of words), then learn which pieces go with which label."""
    model = make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5)),
        LogisticRegression(C=10, max_iter=1000),
    )
    return model.fit(texts, labels)