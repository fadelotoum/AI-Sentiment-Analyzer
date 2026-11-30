import re


def analyze_sentiment(text):
    positive_words = {
        "good", "great", "happy", "love", "excellent",
        "amazing", "wonderful", "perfect", "awesome", "best"
    }

    negative_words = {
        "bad", "sad", "hate", "terrible", "poor",
        "awful", "worst", "angry", "horrible", "disappointed"
    }

    words = re.findall(r"\b[a-z]+\b", text.lower())

    positive_score = sum(word in positive_words for word in words)
    negative_score = sum(word in negative_words for word in words)
    score = positive_score - negative_score

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, score


if __name__ == "__main__":
    text = input("Enter your text: ")
    sentiment, score = analyze_sentiment(text)
    print("Sentiment:", sentiment)
    print("Score:", score)
