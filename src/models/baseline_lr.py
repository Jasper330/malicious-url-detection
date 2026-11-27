import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.base import BaseEstimator, TransformerMixin
import math
import re

class LexicalURLFeatures(BaseEstimator, TransformerMixin):
    """
    Extracts classical hand-engineered lexical features from URL strings:
    - URL length
    - Subdomain count
    - Count of dots, hyphens, underscores, slashes, questions, equals, @
    - Digit ratio
    - Character Shannon entropy
    - Presence of IP address in hostname
    """
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        features = []
        for url in X:
            url_str = str(url)
            length = len(url_str)
            num_dots = url_str.count('.')
            num_hyphens = url_str.count('-')
            num_underscores = url_str.count('_')
            num_slashes = url_str.count('/')
            num_question = url_str.count('?')
            num_equal = url_str.count('=')
            num_at = url_str.count('@')
            num_digits = sum(c.isdigit() for c in url_str)
            digit_ratio = num_digits / max(length, 1)
            
            # Shannon entropy
            char_counts = {}
            for c in url_str:
                char_counts[c] = char_counts.get(c, 0) + 1
            entropy = -sum((cnt / length) * math.log2(cnt / length) for cnt in char_counts.values()) if length > 0 else 0
            
            # IP presence
            has_ip = 1.0 if re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', url_str) else 0.0
            
            features.append([
                length, num_dots, num_hyphens, num_underscores, num_slashes,
                num_question, num_equal, num_at, digit_ratio, entropy, has_ip
            ])
        return np.array(features)

def build_logistic_regression_pipeline():
    """Build a competitive Logistic Regression model combining lexical and char n-gram TF-IDF features."""
    char_tfidf = TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5), max_features=3000)
    lexical = LexicalURLFeatures()
    
    combined_features = FeatureUnion([
        ('tfidf', char_tfidf),
        ('lexical', lexical)
    ])
    
    pipeline = Pipeline([
        ('features', combined_features),
        ('clf', LogisticRegression(max_iter=500, solver='lbfgs', C=1.0, random_state=42))
    ])
    return pipeline

