"""Tricky cases I wanted to check."""
from reviews import classify, weekly_report


def test_hinglish_cold_food():
    assert classify(["khana bilkul thanda tha"])[0]["theme"] == "cold_food"


def test_sarcasm_is_negative():
    got = classify(["great job, half the order is missing 👏"])[0]
    assert got == {"theme": "wrong_item", "sentiment": "negative"}


def test_tie_goes_alphabetically():
    reviews = [{"date": "2026-10-05", "text": text, "theme": theme, "sentiment": "negative"}
               for theme, text in [("price", "costly"), ("app_issue", "crash")]]
    report = weekly_report(reviews, "2026-10-05")
    assert [item["theme"] for item in report] == ["app_issue", "price"]


def test_week_with_no_reviews():
    assert weekly_report([], "2026-10-05") == []