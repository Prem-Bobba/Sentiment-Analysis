import pandas as pd
import re

data = pd.read_csv("reviews.csv")

positive_words = ["love", "excellent", "good"]
negative_words = ["worst", "hate", "bad"]

def clean_text(text):
    text = text.lower()
    text = re.sub("[^a-z ]", "", text)
    return text

def get_sentiment(text):
    words = text.split()
    positive_count = 0
    negative_count = 0

    for word in words:
        if word in positive_words:
            positive_count += 1
        if word in negative_words:
            negative_count += 1

    if positive_count > negative_count:
        return "Positive"
    elif negative_count > positive_count:
        return "Negative"
    else:
        return "Neutral"

data["cleaned"] = data["review"].apply(clean_text)
data["sentiment"] = data["cleaned"].apply(get_sentiment)

data.to_csv("output.csv", index=False)

print("Done")
