# Research note

## 1. What I compared

I used the 600 labelled reviews: 450 to learn from and 150 kept aside for testing
(random split, seed 42). Run `python compare.py` to repeat it.

| Approach | Theme accuracy | Sentiment accuracy | Cost per 1,000 reviews | Notes |
| --- | --- | --- | --- | --- |
| Keywords and rules | 77% | 81% | under 0.1 s, free | Easy to read, misses new words and typos |
| Trained model (TF-IDF + logistic regression) | 86% | 87% | about 0.1 s including training, free | Learns from examples |
| AI model | not tried | not tried | | |

The keyword lists were written while looking at the data, including reviews in the test set,
so their score is probably a little optimistic.

## 2. Labels

I used only the 600 labels. I did not label more reviews or use the unlabelled ones.
Some labels look wrong, for example:

- "Average 😐😐" is labelled `wrong_item`.
- "tiffinrocket. food was cold. and the coupon failed 👎" is labelled `positive`.
- "seriously. 2 hours for a fries??. uninstalling" is labelled `price`, but it is about lateness.

I left them unchanged, so they affect both training and the measured accuracy.

## 3. What I chose and why

The trained model. It was 9 points better on theme and 6 points better on sentiment, and it is
still free and fast enough for 2,000 reviews a week. It uses pieces of words (2 to 5 characters),
which should help with typos and Hinglish spellings.

## 4. Where it goes wrong

- Two problems: "the app froze 3 times while ordering. and the rider was rude" is predicted
  `rude_staff`, but the first complaint is the app.
- Sarcasm: "thanks for delivering my lunch at dinner time. thanks a lot 🤡" is predicted
  `app_issue`, but it means the delivery was late.
- Very short reviews: "expensive 😡😡" is predicted `other` instead of `price`.

## 5. One number that shows it works

Theme accuracy of 86% on 150 reviews the model did not learn from.
