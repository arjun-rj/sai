from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

training_sentences = [
    "open google",
    "go to google",
    "open youtube",
    "play youtube",
    "what is the time",
    "tell me time",
    "open twitter",
    "go to twitter",
    "open facebook",
    "open instagram",
    "open espn",
    "show sports news"
]

labels = [
    "google",
    "google",
    "youtube",
    "youtube",
    "time",
    "time",
    "twitter",
    "twitter",
    "facebook",
    "instagram",
    "espn",
    "sports"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(training_sentences)

model = MultinomialNB()

model.fit(X, labels)


def predict_command(text: str) -> str:
    if not text:
        return ""
    text_vector = vectorizer.transform([text])
    prediction = model.predict(text_vector)
    return prediction[0]
