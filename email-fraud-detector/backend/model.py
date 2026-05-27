"""
Machine Learning Model Module
Handles loading and inference of the trained fraud detection model
"""

import joblib
from pathlib import Path


class FraudDetectionModel:
    """Wrapper class for fraud detection ML model"""
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.model_path = Path(__file__).parent / "saved_model.pkl"
        self.vectorizer_path = Path(__file__).parent / "vectorizer.pkl"
    
    def load_model(self):
        """Load the trained model and vectorizer from disk"""
        try:
            self.model = joblib.load(self.model_path)
            self.vectorizer = joblib.load(self.vectorizer_path)
            print("✓ Model and vectorizer loaded successfully")
        except FileNotFoundError:
            raise FileNotFoundError(
                "Model files not found. Please run train_model.py first to train and save the model."
            )
    
    def predict(self, text: str) -> float:
        """
        Predict fraud probability for given email text
        
        Args:
            text: Combined email subject and body
            
        Returns:
            float: Fraud probability (0-1)
        """
        if self.model is None or self.vectorizer is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")
        
        # Transform text using TF-IDF vectorizer
        text_vectorized = self.vectorizer.transform([text])
        
        # Get probability of fraud class (index 1)
        fraud_probability = self.model.predict_proba(text_vectorized)[0][1]
        
        return float(fraud_probability)
