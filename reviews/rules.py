"""Method 1: guess the theme by looking for keywords."""

KEYWORDS = {
    "late_delivery": ["late", "delay", "took forever", "bahut time", "abhi tak", "still waiting"],
    "cold_food": ["cold", "thanda", "chilled", "lukewarm", "not even warm", "freezing"],
    "wrong_item": ["wrong", "galat", "missing", "got only", "instead of"],
    "rude_staff": ["rude", "shouted", "yelled", "badtameezi", "bad language", "attitude", "hung up"],
    "price": ["expensive", "costly", "mehenga", "pricey", "fee", "charge"],
    "app_issue": ["app ", "payment", "coupon", "otp", "refund", "checkout"],
}


def guess_theme(text):
    """The theme whose keyword appears first in the review, else "other"."""
    text = text.lower()
    found = []
    for theme, words in KEYWORDS.items():
        for word in words:
            if word in text:
                found.append((text.find(word), theme))
    return min(found)[1] if found else "other"



GOOD_WORDS = ["amazing", "perfect", "love", "loved", "yummy", "tasty", "happy", "thank", "polite", "badhiya",
              "maza", "recommend", "superb", "nice", "good", "great", "10/10"]
BAD_WORDS = ["worst", "bekaar", "pathetic", "disappointed", "never ordering", "uninstalling", "1 star",
             "bakwas", "please fix"]


def guess_sentiment(text):
    """Complaints are negative, praise is positive, anything else is neutral."""
    text = text.lower()
    if any(word in text for word in BAD_WORDS) or guess_theme(text) != "other":
        return "negative"
    if any(word in text for word in GOOD_WORDS):
        return "positive"
    return "neutral"