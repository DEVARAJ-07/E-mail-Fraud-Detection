"""
Model Training Script
Creates synthetic training data and trains the fraud detection model
"""

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


# Synthetic training data
# Label 0 = Legitimate, Label 1 = Fraud/Phishing
TRAINING_DATA = [
    # Legitimate emails
    ("Meeting tomorrow at 10am to discuss Q4 results", 0),
    ("Your package has been delivered successfully", 0),
    ("Weekly team update: Project on track", 0),
    ("Reminder: Performance review next week", 0),
    ("Lunch plans for Friday?", 0),
    ("Project proposal attached for your review", 0),
    ("Monthly newsletter - Company updates", 0),
    ("Conference call scheduled for Thursday", 0),
    ("Thank you for your purchase", 0),
    ("Your subscription has been renewed", 0),
    ("Welcome to our service", 0),
    ("Invoice for services rendered last month", 0),
    ("Meeting minutes from yesterday", 0),
    ("New feature announcement", 0),
    ("Team building event next month", 0),
    
    # Phishing/Fraud emails
    ("URGENT: Your account will be closed immediately", 1),
    ("Action required: Verify your bank account now", 1),
    ("CEO requests immediate wire transfer to this account", 1),
    ("Final notice: Update payment information ASAP", 1),
    ("Your account has been compromised, click here immediately", 1),
    ("Urgent payment required or service will be terminated", 1),
    ("Director needs you to purchase gift cards urgently", 1),
    ("Verify your credit card immediately to avoid suspension", 1),
    ("ASAP: Wire transfer needed for urgent business deal", 1),
    ("Action required: Confirm your account details now", 1),
    ("Manager requests immediate payment to external vendor", 1),
    ("Final warning: Your account expires today", 1),
    ("Urgent: Update your password immediately or lose access", 1),
    ("CEO: Need you to transfer funds ASAP for acquisition", 1),
    ("Limited time: Verify account or face permanent closure", 1),
    ("Critical: Immediate action required on invoice payment", 1),
    ("Administrator alert: Your account suspended, verify now", 1),
    ("Urgent wire transfer request from executive office", 1),
    ("Deadline today: Confirm bank details or lose funds", 1),
    ("Act now: Refund available but expires in 2 hours", 1),
]


def train_and_save_model():
    """Train the fraud detection model and save it to disk"""
    
    print("🚀 Starting model training...")
    print(f"📊 Training data: {len(TRAINING_DATA)} samples")
    
    # Separate features and labels
    texts = [text for text, label in TRAINING_DATA]
    labels = [label for text, label in TRAINING_DATA]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.2, random_state=42
    )
    
    print(f"✓ Train set: {len(X_train)} samples")
    print(f"✓ Test set: {len(X_test)} samples")
    
    # Create TF-IDF vectorizer
    print("\n🔄 Creating TF-IDF vectorizer...")
    vectorizer = TfidfVectorizer(
        max_features=100,
        ngram_range=(1, 2),  # Use unigrams and bigrams
        stop_words='english'
    )
    
    # Transform training data
    X_train_vectorized = vectorizer.fit_transform(X_train)
    X_test_vectorized = vectorizer.transform(X_test)
    
    print(f"✓ Vocabulary size: {len(vectorizer.vocabulary_)}")
    
    # Train Logistic Regression model
    print("\n🤖 Training Logistic Regression classifier...")
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train_vectorized, y_train)
    
    print("✓ Model trained successfully")
    
    # Evaluate model
    print("\n📈 Model Evaluation:")
    train_accuracy = accuracy_score(y_train, model.predict(X_train_vectorized))
    test_accuracy = accuracy_score(y_test, model.predict(X_test_vectorized))
    
    print(f"Training Accuracy: {train_accuracy:.2%}")
    print(f"Test Accuracy: {test_accuracy:.2%}")
    
    print("\n📊 Classification Report:")
    y_pred = model.predict(X_test_vectorized)
    print(classification_report(y_test, y_pred, target_names=['Legitimate', 'Fraud']))
    
    # Save model and vectorizer
    print("\n💾 Saving model and vectorizer...")
    joblib.dump(model, "saved_model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")
    
    print("✓ Model saved as 'saved_model.pkl'")
    print("✓ Vectorizer saved as 'vectorizer.pkl'")
    print("\n✅ Training complete! Model is ready for inference.")


if __name__ == "__main__":
    train_and_save_model()
