"""Theme and sentiment for TiffinRocket reviews, and the weekly report.

Write `classify` and `weekly_report` so they do exactly what their docstrings say. `load_reviews` is done for you.
Use any approach you like (rules, a trained model, an AI model through llm.py, or a mix): RESEARCH.md says why.
You may add files, modules and packages (list them in requirements.txt), but keep these two functions importable
as `from reviews import classify, weekly_report`.
"""
from __future__ import annotations

import csv
from datetime import date
from functools import lru_cache
from pathlib import Path

from .model import train

THEMES = ("late_delivery", "cold_food", "wrong_item", "rude_staff", "price", "app_issue", "other")
SENTIMENTS = ("positive", "negative", "neutral")
DATA = Path(__file__).resolve().parents[1] / "data" / "reviews.csv"


def load_reviews(path: str | Path = DATA) -> list[dict]:
    """Every row of reviews.csv as a dict of strings: review_id, date, text, theme, sentiment
    (theme and sentiment are "" when the review is not labelled). Done for you."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def classify(texts: list[str]) -> list[dict]:
    """One {"theme": str, "sentiment": str} per text, in the same order (an empty list gives []).

    theme is one of THEMES: the main problem the review is about. When a review mentions two problems, it is the
    one the customer complains about first and most. A review with no problem (praise, "it was ok", or a complaint
    that is none of the six, such as the taste) is "other".
    sentiment is one of SENTIMENTS: how the customer feels. Sarcasm counts as what they mean:
    "great, only 90 minutes late" is negative.

    We call it on a few hundred reviews you have never seen, written the same way as yours.
    """
    if not texts:
        return []
    themes = _trained_model("theme").predict(texts)
    sentiments = _trained_model("sentiment").predict(texts)
    return [{"theme": str(t), "sentiment": str(m)} for t, m in zip(themes, sentiments)]


@lru_cache
def _trained_model(label):
    """Train once on the labelled reviews, then reuse it."""
    rows = [row for row in load_reviews() if row[label]]
    return train([row["text"] for row in rows], [row[label] for row in rows])


def weekly_report(reviews: list[dict], week_start: str) -> list[dict]:
    """The top 3 problems in one week, as [{"theme": str, "count": int, "example": str}, ...].

    reviews: dicts with at least "date" ("YYYY-MM-DD") and "text". If a review already has "theme" and "sentiment"
    (both non-empty), use them as they are; otherwise classify it.
    week_start: "YYYY-MM-DD"; the week is that day and the 6 days after it. Ignore reviews outside the week.

    Count only negative reviews, and never the theme "other". Return the 3 themes with the most such reviews,
    most first (a tie goes in alphabetical order of theme); fewer if fewer themes have any. count is the number of
    those reviews; example is the text of the earliest one (by date, then by its place in the list).
    """
    problems = {}
    for review in sorted(_reviews_in_week(reviews, week_start), key=lambda r: r["date"]):
        label = _label_of(review)
        if label["sentiment"] == "negative" and label["theme"] != "other":
            problems.setdefault(label["theme"], []).append(review["text"])
    top = sorted(problems, key=lambda theme: (-len(problems[theme]), theme))[:3]
    return [{"theme": t, "count": len(problems[t]), "example": problems[t][0]} for t in top]


def _reviews_in_week(reviews, week_start):
    start = date.fromisoformat(week_start)
    return [r for r in reviews if 0 <= (date.fromisoformat(r["date"]) - start).days < 7]


def _label_of(review):
    """Use the review's own labels if it has both, otherwise classify it."""
    if review.get("theme") and review.get("sentiment"):
        return review
    return classify([review["text"]])[0]
