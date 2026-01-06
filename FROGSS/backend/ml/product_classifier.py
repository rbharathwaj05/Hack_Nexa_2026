# backend/ml/product_classifier.py
"""
Machine Learning module for product classification and recommendation.
Uses real ecommerce data from CSV to train models.
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os
import logging
from pathlib import Path

logger = logging.getLogger("ml_classifier")

# Models storage
MODELS_DIR = Path(__file__).parent / "models"
MODELS_DIR.mkdir(exist_ok=True)

class ProductClassifier:
    """Train and predict product categories based on CSV data."""
    
    def __init__(self):
        self.category_model = None
        self.tfidf = None
        self.le = None
        self.is_trained = False
        self.product_cache = {}
        
    def train_from_csv(self, csv_path: str):
        """
        Train models from CSV data.
        """
        logger.info(f"Starting model training from {csv_path}")
        
        try:
            # Load data
            df = pd.read_csv(csv_path)
            logger.info(f"Loaded {len(df)} products from CSV")
            
            # Extract features and labels
            # Assume columns: product_id, store, country, ..., category
            if 'category' not in df.columns:
                logger.warning("No 'category' column found. Using last column as category.")
                df['category'] = df.iloc[:, -1]
            
            # Get product descriptions (combine relevant text fields)
            df['description'] = df.iloc[:, 3:8].fillna('').agg(' '.join, axis=1)
            df['description'] = df['description'].fillna('')
            
            # Remove empty descriptions
            df = df[df['description'].str.len() > 0]
            df = df[df['category'].notna()]
            
            logger.info(f"Using {len(df)} products with descriptions for training")
            
            if len(df) == 0:
                logger.warning("No valid training data found")
                self.is_trained = False
                return False
            
            # Prepare features and labels
            X = df['description'].values
            y = df['category'].fillna('UNKNOWN').values
            
            # TF-IDF vectorization
            self.tfidf = TfidfVectorizer(max_features=500, stop_words='english')
            X_tfidf = self.tfidf.fit_transform(X)
            
            logger.info(f"TF-IDF created with {X_tfidf.shape[1]} features")
            
            # Label encoding
            self.le = LabelEncoder()
            y_encoded = self.le.fit_transform(y)
            
            logger.info(f"Found {len(self.le.classes_)} unique categories")
            
            # Train classifier
            self.category_model = RandomForestClassifier(
                n_estimators=50,
                max_depth=10,
                random_state=42,
                n_jobs=-1
            )
            self.category_model.fit(X_tfidf, y_encoded)
            
            logger.info("Model training complete!")
            self.is_trained = True
            
            # Save models
            self.save_models()
            
            return True
            
        except Exception as e:
            logger.exception(f"Error during training: {e}")
            self.is_trained = False
            return False
    
    def predict_category(self, text: str) -> dict:
        """
        Predict product category from text.
        """
        if not self.is_trained or not self.tfidf or not self.category_model:
            logger.warning("Model not trained. Loading from disk...")
            if not self.load_models():
                return {"category": "UNKNOWN", "confidence": 0.0, "categories": []}
        
        try:
            # Vectorize input
            X = self.tfidf.transform([text])
            
            # Predict
            pred = self.category_model.predict(X)[0]
            proba = self.category_model.predict_proba(X)[0]
            
            category = self.le.inverse_transform([pred])[0]
            confidence = float(np.max(proba))
            
            # Top 3 predictions
            top_indices = np.argsort(proba)[-3:][::-1]
            categories = [
                {
                    "category": self.le.inverse_transform([idx])[0],
                    "confidence": float(proba[idx])
                }
                for idx in top_indices
            ]
            
            return {
                "category": category,
                "confidence": confidence,
                "categories": categories
            }
            
        except Exception as e:
            logger.exception(f"Prediction error: {e}")
            return {"category": "UNKNOWN", "confidence": 0.0, "categories": []}
    
    def save_models(self):
        """Save trained models to disk."""
        try:
            joblib.dump(self.category_model, MODELS_DIR / "category_model.pkl")
            joblib.dump(self.tfidf, MODELS_DIR / "tfidf_vectorizer.pkl")
            joblib.dump(self.le, MODELS_DIR / "label_encoder.pkl")
            logger.info("Models saved successfully")
        except Exception as e:
            logger.exception(f"Error saving models: {e}")
    
    def load_models(self) -> bool:
        """Load models from disk."""
        try:
            if (MODELS_DIR / "category_model.pkl").exists():
                self.category_model = joblib.load(MODELS_DIR / "category_model.pkl")
                self.tfidf = joblib.load(MODELS_DIR / "tfidf_vectorizer.pkl")
                self.le = joblib.load(MODELS_DIR / "label_encoder.pkl")
                self.is_trained = True
                logger.info("Models loaded from disk")
                return True
            return False
        except Exception as e:
            logger.exception(f"Error loading models: {e}")
            return False


class ProductRecommender:
    """Recommend products based on purchase history and patterns."""
    
    def __init__(self):
        self.product_data = None
        self.recommendations = {}
        
    def load_products(self, csv_path: str):
        """Load product data from CSV."""
        try:
            self.product_data = pd.read_csv(csv_path)
            logger.info(f"Loaded {len(self.product_data)} products")
            return True
        except Exception as e:
            logger.exception(f"Error loading products: {e}")
            return False
    
    def get_top_products(self, category: str = None, limit: int = 5) -> list:
        """Get top products by category."""
        if self.product_data is None:
            return []
        
        try:
            df = self.product_data.copy()
            
            if category:
                df = df[df.iloc[:, -1] == category]
            
            # Get unique products
            products = df.head(limit).to_dict('records')
            
            return [
                {
                    "product_id": p.get(list(p.keys())[0], ""),
                    "store": p.get(list(p.keys())[1], ""),
                    "category": p.get(list(p.keys())[-1], ""),
                }
                for p in products
            ]
        except Exception as e:
            logger.exception(f"Error getting products: {e}")
            return []
    
    def recommend(self, customer_history: list, limit: int = 3) -> list:
        """Recommend products based on customer history."""
        if not customer_history or self.product_data is None:
            return self.get_top_products(limit=limit)
        
        try:
            # Get categories from history
            categories = [item.get("category") for item in customer_history if "category" in item]
            
            recommendations = []
            for category in set(categories):
                products = self.get_top_products(category, limit)
                recommendations.extend(products)
            
            return recommendations[:limit]
        except Exception as e:
            logger.exception(f"Error generating recommendations: {e}")
            return []


# Global instances
_classifier = None
_recommender = None


def get_classifier() -> ProductClassifier:
    """Get or create global classifier."""
    global _classifier
    if _classifier is None:
        _classifier = ProductClassifier()
        # Try to load existing models
        if not _classifier.load_models():
            # Train new models
            csv_path = "ecommerce/ecom_product_data.csv"
            if os.path.exists(csv_path):
                _classifier.train_from_csv(csv_path)
    return _classifier


def get_recommender() -> ProductRecommender:
    """Get or create global recommender."""
    global _recommender
    if _recommender is None:
        _recommender = ProductRecommender()
        csv_path = "ecommerce/ecom_product_data.csv"
        if os.path.exists(csv_path):
            _recommender.load_products(csv_path)
    return _recommender
