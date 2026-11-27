import os
import io
import csv
import json
import pandas as pd
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from pydantic import BaseModel

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pipeline.predictor import MaliciousURLPredictor

app = FastAPI(
    title="Character-Level Deep Learning Malicious URL Detection API",
    description="Final-Year Major Project Stage-I System - VJIT CSE (AI&ML)",
    version="1.0.0"
)

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
STATIC_DIR = os.path.join(FRONTEND_DIR, "static")
TEMPLATES_DIR = os.path.join(FRONTEND_DIR, "templates")
EVAL_DIR = os.path.join(BASE_DIR, "evaluation")
DIAGRAMS_DIR = os.path.join(BASE_DIR, "diagrams")

# Mount static asset folders
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(EVAL_DIR, exist_ok=True)
os.makedirs(DIAGRAMS_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/evaluation_assets", StaticFiles(directory=EVAL_DIR), name="evaluation_assets")
app.mount("/diagrams_assets", StaticFiles(directory=DIAGRAMS_DIR), name="diagrams_assets")

templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Initialize Predictor Singleton
try:
    predictor = MaliciousURLPredictor(
        model_path=os.path.join(BASE_DIR, "models", "cnn_bilstm_best.pt"),
        tokenizer_path=os.path.join(BASE_DIR, "models", "tokenizer.json")
    )
    print("Predictor pipeline initialized successfully.")
except Exception as e:
    print(f"Warning: Could not initialize predictor on startup: {e}")
    predictor = None

class URLScanRequest(BaseModel):
    url: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Render the main single-page web dashboard."""
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/scan")
async def scan_single_url(payload: URLScanRequest):
    """Endpoint for single URL prediction and heuristic assessment."""
    if not predictor:
        raise HTTPException(status_code=503, detail="Predictor model is not loaded.")
    if not payload.url or not payload.url.strip():
        raise HTTPException(status_code=400, detail="URL field cannot be empty.")
        
    result = predictor.predict_one(payload.url.strip())
    return result

@app.post("/api/batch-scan")
async def scan_batch_urls(file: UploadFile = File(...)):
    """Endpoint for uploading CSV files containing URLs and running batch classification."""
    if not predictor:
        raise HTTPException(status_code=503, detail="Predictor model is not loaded.")
        
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")
        
    try:
        content = await file.read()
        df = pd.read_csv(io.BytesIO(content))
        
        # Locate URL column
        url_col = None
        for col in df.columns:
            if "url" in col.lower() or "link" in col.lower() or "domain" in col.lower():
                url_col = col
                break
        if url_col is None:
            # Fallback to first text column
            url_col = df.columns[0]
            
        urls = df[url_col].dropna().astype(str).tolist()
        # Cap batch size to 1000 for responsive UI demonstration
        if len(urls) > 1000:
            urls = urls[:1000]
            
        predictions = predictor.predict_batch(urls)
        
        malicious_count = sum(1 for p in predictions if p.get("is_malicious", False))
        legitimate_count = len(predictions) - malicious_count
        
        return {
            "total_scanned": len(predictions),
            "malicious_count": malicious_count,
            "legitimate_count": legitimate_count,
            "results": predictions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process CSV: {str(e)}")

@app.post("/api/batch-export")
async def export_batch_results(payload: dict):
    """Export scanned batch results as a downloadable CSV."""
    results = payload.get("results", [])
    if not results:
        raise HTTPException(status_code=400, detail="No scan results provided for export.")
        
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["URL", "Prediction", "Confidence (%)", "Risk Level", "Probability Malicious", "Shannon Entropy", "IP Present", "Explanation"])
    
    for r in results:
        h = r.get("heuristics", {})
        writer.writerow([
            r.get("url", ""),
            r.get("prediction", ""),
            r.get("confidence_percentage", 0),
            r.get("risk_level", ""),
            r.get("probability_malicious", 0),
            h.get("entropy", 0),
            "Yes" if h.get("has_ip") else "No",
            r.get("explanation", "")
        ])
        
    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=malicious_url_scan_results.csv"}
    )

@app.get("/api/model-info")
async def get_model_info():
    """Retrieve detailed architecture parameters and specifications."""
    return {
        "project_title": "Deep Learning-Based Detection of Malicious URLs Using Character-Level Representation",
        "domain": "Cybersecurity & Phishing URL Detection",
        "institution": "Vidya Jyothi Institute of Technology (VJIT), Hyderabad",
        "department": "Computer Science & Engineering (AI & ML)",
        "academic_year": "2025 - 2026",
        "architecture": {
            "model_type": "CNN-BiLSTM Hybrid",
            "vocabulary_size": predictor.tokenizer.vocab_size if predictor else 97,
            "max_sequence_length": 200,
            "embedding_dimension": 64,
            "conv1d_filters": 128,
            "kernel_size": 3,
            "pooling": "MaxPool1D (stride=2)",
            "bilstm_hidden_units": 64,
            "bidirectional": True,
            "lstm_output_dim": 128,
            "dense_head": [128, 64, 1],
            "activation": "Sigmoid (Output) / ReLU (Hidden)",
            "dropout": 0.3
        },
        "dataset_info": {
            "source": "Kaggle Malicious URLs Benchmark (sid321axn)",
            "raw_samples": 651191,
            "stratified_sample": 30000,
            "train_set": 24000,
            "val_set": 3000,
            "test_set": 3000,
            "balance": "50% Legitimate (Benign), 50% Malicious (Phishing, Malware, Defacement)"
        }
    }

@app.get("/api/evaluation")
async def get_evaluation_metrics():
    """Retrieve test set evaluation metrics across all three benchmark models."""
    metrics_file = os.path.join(EVAL_DIR, "metrics.json")
    if os.path.exists(metrics_file):
        with open(metrics_file, "r") as f:
            return json.load(f)
    return {"error": "Evaluation metrics not found. Run evaluation script first."}
