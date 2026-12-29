from sklearn.model_selection import train_test_split

from reviews.classifier import load_reviews
from reviews.model import train
from reviews.rules import guess_sentiment, guess_theme

labelled = [row for row in load_reviews() if row["theme"]]
learn, test = train_test_split(labelled, test_size=150, random_state=42)
texts = [row["text"] for row in test]

for name, guess in [("theme", guess_theme), ("sentiment", guess_sentiment)]:
    model = train([row["text"] for row in learn], [row[name] for row in learn])
    for method, guesses in [("keywords", [guess(t) for t in texts]), ("model", model.predict(texts))]:
        score = sum(g == row[name] for g, row in zip(guesses, test)) / len(test)
        print(f"{name:10}{method:10}{score:.0%}")