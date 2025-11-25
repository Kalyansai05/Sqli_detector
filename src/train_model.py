
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from scipy.sparse import hstack
from sklearn.metrics import classification_report, confusion_matrix
from src.preprocess import normalize_text, features_from_text

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(ROOT, "data", "sqli_data.csv")
MODELS_DIR = os.path.join(ROOT, "models")
os.makedirs(MODELS_DIR, exist_ok=True)

print("Loading data from:", DATA_PATH)
df = pd.read_csv(DATA_PATH)
df['text'] = df['text'].astype(str).apply(normalize_text)

X = df['text']
y = df['label']

# Train/test split (stratify)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Text TF-IDF
tfidf = TfidfVectorizer(ngram_range=(1,3), max_features=4000)
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# Numeric features
X_train_num = features_from_text(X_train)
X_test_num = features_from_text(X_test)

scaler = StandardScaler(with_mean=False)
X_train_num_s = scaler.fit_transform(X_train_num)
X_test_num_s = scaler.transform(X_test_num)

# Combine
X_train_comb = hstack([X_train_tfidf, X_train_num_s])
X_test_comb = hstack([X_test_tfidf, X_test_num_s])

# Train
model = LogisticRegression(max_iter=2000)
print("Training model...")
model.fit(X_train_comb, y_train)

# Evaluate
pred = model.predict(X_test_comb)
print("Classification report:")
print(classification_report(y_test, pred))
print("Confusion matrix:")
print(confusion_matrix(y_test, pred))

# Save
joblib.dump(model, os.path.join(MODELS_DIR, "model.joblib"))
joblib.dump(tfidf, os.path.join(MODELS_DIR, "tfidf.joblib"))
joblib.dump(scaler, os.path.join(MODELS_DIR, "scaler.joblib"))
print("Saved artifacts to:", MODELS_DIR)
