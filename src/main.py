def analyze_sentiment(text):
    positive_words = {"good", "great", "happy", "love", "excellent"}
    negative_words = {"bad", "sad", "hate", "terrible", "poor"}

    words = text.lower().split()

    positive_score = sum(word in positive_words for word in words)
    negative_score = sum(word in negative_words for word in words)

    if positive_score > negative_score:
        return "Positive"
    if negative_score > positive_score:
        return "Negative"
    return "Neutral"


if __name__ == "__main__":
    text = input("Enter your text: ")
    print("Sentiment:", analyze_sentiment(text))
