import os
import re
import math
import torch
import numpy as np
from src.preprocessing.tokenizer import CharacterTokenizer
from src.models.cnn_bilstm import CNNBiLSTM

class MaliciousURLPredictor:
    """
    Reusable prediction and inference pipeline for Character-Level Malicious URL Detection.
    Provides single URL scanning, batch URL processing, risk scoring, and heuristic explainability.
    """
    def __init__(self, model_path="models/cnn_bilstm_best.pt", tokenizer_path="models/tokenizer.json", device=None):
        if device is None:
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        else:
            self.device = torch.device(device)
            
        self.tokenizer = CharacterTokenizer.load(tokenizer_path)
        self.model = CNNBiLSTM(
            vocab_size=self.tokenizer.vocab_size,
            embed_dim=64,
            cnn_filters=128,
            lstm_hidden=64
        )
        self.model.load_state_dict(torch.load(model_path, map_location=self.device, weights_only=True))
        self.model.to(self.device)
        self.model.eval()

    def _extract_heuristics(self, url: str):
        """Extract interpretable lexical and structural characteristics of the URL."""
        length = len(url)
        num_dots = url.count('.')
        num_hyphens = url.count('-')
        num_slashes = url.count('/')
        num_digits = sum(c.isdigit() for c in url)
        digit_ratio = (num_digits / max(length, 1)) * 100
        
        # Shannon Entropy
        char_counts = {}
        for c in url:
            char_counts[c] = char_counts.get(c, 0) + 1
        entropy = -sum((cnt / length) * math.log2(cnt / length) for cnt in char_counts.values()) if length > 0 else 0
        
        has_ip = bool(re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', url))
        
        suspicious_keywords = ["login", "verify", "signin", "account", "update", "banking", "secure", "ebay", "paypal", "admin", "wallet", "free", "gift", "bonus"]
        detected_keywords = [kw for kw in suspicious_keywords if kw in url.lower()]
        
        return {
            "length": length,
            "num_dots": num_dots,
            "num_hyphens": num_hyphens,
            "num_slashes": num_slashes,
            "digit_ratio": round(digit_ratio, 2),
            "entropy": round(entropy, 2),
            "has_ip": has_ip,
            "suspicious_keywords": detected_keywords
        }

    def predict_one(self, url: str) -> dict:
        """
        Predict whether a single URL is Legitimate or Malicious.
        Returns prediction, calibrated confidence, risk level, character token summary, and explanation.
        """
        if not url or not isinstance(url, str) or not url.strip():
            return {
                "url": url,
                "error": "Invalid URL input. Please enter a valid URL string.",
                "valid": False
            }
            
        cleaned_url = self.tokenizer.clean_url(url)
        encoded = self.tokenizer.encode(cleaned_url)
        
        input_tensor = torch.tensor([encoded], dtype=torch.long).to(self.device)
        
        with torch.no_grad():
            logits = self.model(input_tensor)
            prob_malicious = float(torch.sigmoid(logits).cpu().item())
            
        is_malicious = prob_malicious >= 0.5
        prediction = "Malicious" if is_malicious else "Legitimate"
        confidence = prob_malicious if is_malicious else (1.0 - prob_malicious)
        
        # Risk tier calculation
        if prob_malicious >= 0.80:
            risk_level = "CRITICAL"
            badge_color = "#D32F2F"
        elif prob_malicious >= 0.50:
            risk_level = "HIGH RISK"
            badge_color = "#F57C00"
        elif prob_malicious >= 0.20:
            risk_level = "LOW / MODERATE"
            badge_color = "#FBC02D"
        else:
            risk_level = "SAFE / CLEAN"
            badge_color = "#388E3C"
            
        heuristics = self._extract_heuristics(cleaned_url)
        
        # Generate human-readable explanation
        reasons = []
        if is_malicious:
            reasons.append(f"Model identified high-risk character sequence n-grams typical of phishing/malware links.")
            if heuristics["has_ip"]:
                reasons.append("Contains direct raw IP address in host rather than registered domain name.")
            if heuristics["num_dots"] > 3:
                reasons.append(f"Abnormally high dot count ({heuristics['num_dots']}) indicating deep subdomain deception.")
            if heuristics["entropy"] > 4.2:
                reasons.append(f"Elevated character entropy ({heuristics['entropy']:.2f}) indicates randomized or obfuscated URL tokens.")
            if heuristics["suspicious_keywords"]:
                reasons.append(f"Contains security-sensitive credential keywords: {', '.join(heuristics['suspicious_keywords'])}.")
            if heuristics["length"] > 75:
                reasons.append(f"Long URL string ({heuristics['length']} chars) commonly used to conceal payload parameters.")
        else:
            reasons.append("Character sequence structure conforms to standard legitimate domain and path patterns.")
            if heuristics["entropy"] <= 4.0:
                reasons.append("Standard lexical entropy with conventional lexical readability.")
            if not heuristics["has_ip"]:
                reasons.append("Standard host domain structure with no suspicious IP-based redirection.")
                
        explanation = " ".join(reasons)
        
        limitations = (
            "Classification operates purely on character-level lexical patterns of the URL string. "
            "It does not perform real-time DNS resolution, live website DOM content analysis, "
            "or external sandbox execution. Compromised legitimate domains may occasionally yield false negatives."
        )
        
        return {
            "url": cleaned_url,
            "raw_input": url,
            "prediction": prediction,
            "is_malicious": is_malicious,
            "probability_malicious": round(prob_malicious, 4),
            "confidence_percentage": round(confidence * 100, 2),
            "risk_level": risk_level,
            "badge_color": badge_color,
            "heuristics": heuristics,
            "explanation": explanation,
            "limitations": limitations,
            "encoded_tokens_count": len([i for i in encoded if i != 0]),
            "valid": True
        }

    def predict_batch(self, urls: list) -> list:
        """Batch inference for a list of URL strings."""
        results = []
        for u in urls:
            results.append(self.predict_one(str(u)))
        return results

