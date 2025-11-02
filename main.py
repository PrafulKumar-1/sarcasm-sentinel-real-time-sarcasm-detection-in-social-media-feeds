import nltk
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import re
import random

# Download necessary NLTK resources (if not already downloaded)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# 1. Data Preparation (Synthetic Data)
# Simulate a small social media feed with sarcastic and non-sarcastic comments
data = [
    ("This is just great.", 1),  # Sarcastic (1)
    ("I love being stuck in traffic.", 1),  # Sarcastic (1)
    ("What a fantastic day!", 1),  # Sarcastic (1)
    ("The weather is absolutely perfect today.", 0),  # Non-sarcastic (0)
    ("I am having a wonderful time.", 0),  # Non-sarcastic (0)
    ("This is a really interesting book.", 0),  # Non-sarcastic (0)
    ("Oh, fantastic, another meeting.", 1),  # Sarcastic (1)
    ("I'm so excited to do laundry.", 1),  # Sarcastic (1)
    ("The food was amazing!", 0),  # Non-sarcastic (0)
    ("I had a productive day at work.", 0),  # Non-sarcastic (0)
    ("Yeah, right.", 1), # Sarcastic
    ("Sure, that's believable.", 1), # Sarcastic
    ("I'm thrilled to be awake at 5 AM.", 1), # Sarcastic
    ("This is exactly what I wanted.", 1), # Sarcastic
    ("Everything is going according to plan.", 0), # Non-sarcastic
    ("I'm feeling really positive today.", 0), # Non-sarcastic
    ("The project is progressing smoothly.", 0) # Non-sarcastic
]

random.shuffle(data) # Shuffle to avoid any ordering bias

# Separate text and labels
text_data = [item[0] for item in data]
labels = [item[1] for item in data]

# 2. Text Preprocessing
def preprocess_text(text):
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = text.lower()  # Lowercase
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text)
    filtered_text = [w for w in word_tokens if not w in stop_words]
    return " ".join(filtered_text)

processed_text = [preprocess_text(text) for text in text_data]

# 3. Feature Extraction (TF-IDF)
tfidf_vectorizer = TfidfVectorizer()
tfidf_vectors = tfidf_vectorizer.fit_transform(processed_text)

# 4. Model Training (Naive Bayes)
X_train, X_test, y_train, y_test = train_test_split(tfidf_vectors, labels, test_size=0.2, random_state=42)

model = MultinomialNB()
model.fit(X_train, y_train)

# 5. Model Evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))

# 6. Real-time Prediction Simulation (Example)
def predict_sarcasm(text):
    processed_input = preprocess_text(text)
    tfidf_input = tfidf_vectorizer.transform([processed_input])
    prediction = model.predict(tfidf_input)[0]
    return "Sarcastic" if prediction == 1 else "Not Sarcastic"

# Simulate a social media stream
social_media_stream = [
    "Oh great, my phone died.",
    "I'm so happy to be working on a Sunday.",
    "The sun is shining and birds are singing.",
    "This is the best day ever!",
    "I just love cleaning the bathroom."
]

print("\nReal-time Sarcasm Detection:")
for comment in social_media_stream:
    prediction = predict_sarcasm(comment)
    print(f"Comment: {comment} - Prediction: {prediction}")