import os
import sys
import time
import json
import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import ReduceLROnPlateau
import matplotlib.pyplot as plt

# Ensure root workspace is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.preprocessing.tokenizer import CharacterTokenizer
from src.preprocessing.data_loader import prepare_dataset, get_dataloaders
from src.models.cnn_bilstm import CNNBiLSTM
from src.models.baseline_cnn import BaselineCNN
from src.models.baseline_lr import build_logistic_regression_pipeline

def train_torch_model(model, train_loader, val_loader, epochs=6, lr=0.001, device="cpu", model_name="model"):
    """Train a PyTorch neural network model with validation and checkpointing."""
    model = model.to(device)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=1)
    
    history = {"train_loss": [], "val_loss": [], "train_acc": [], "val_acc": []}
    best_val_loss = float('inf')
    best_state = None
    
    print(f"\n--- Training {model_name} on {device} ({epochs} epochs) ---")
    start_time = time.time()
    
    for epoch in range(1, epochs + 1):
        # Training phase
        model.train()
        total_train_loss = 0.0
        correct_train = 0
        total_train = 0
        
        for batch in train_loader:
            x = batch["input_ids"].to(device)
            y = batch["label"].to(device)
            
            optimizer.zero_grad()
            logits = model(x)
            loss = criterion(logits, y)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=3.0)
            optimizer.step()
            
            total_train_loss += loss.item() * len(y)
            preds = (torch.sigmoid(logits) >= 0.5).float()
            correct_train += (preds == y).sum().item()
            total_train += len(y)
            
        train_loss = total_train_loss / total_train
        train_acc = correct_train / total_train
        
        # Validation phase
        model.eval()
        total_val_loss = 0.0
        correct_val = 0
        total_val = 0
        
        with torch.no_grad():
            for batch in val_loader:
                x = batch["input_ids"].to(device)
                y = batch["label"].to(device)
                logits = model(x)
                loss = criterion(logits, y)
                total_val_loss += loss.item() * len(y)
                preds = (torch.sigmoid(logits) >= 0.5).float()
                correct_val += (preds == y).sum().item()
                total_val += len(y)
                
        val_loss = total_val_loss / total_val
        val_acc = correct_val / total_val
        scheduler.step(val_loss)
        
        history["train_loss"].append(train_loss)
        history["val_loss"].append(val_loss)
        history["train_acc"].append(train_acc)
        history["val_acc"].append(val_acc)
        
        print(f"Epoch {epoch:02d}/{epochs:02d} | Train Loss: {train_loss:.4f} Acc: {train_acc*100:.2f}% | Val Loss: {val_loss:.4f} Acc: {val_acc*100:.2f}%", flush=True)
        
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_state = model.state_dict().copy()
            
    elapsed = time.time() - start_time
    print(f"{model_name} training completed in {elapsed:.1f}s. Best Val Loss: {best_val_loss:.4f}", flush=True)
    if best_state is not None:
        model.load_state_dict(best_state)
    return model, history

def main(sample_size=30000, epochs=4):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using compute device: {device}", flush=True)
    
    # 1. Prepare data splits
    train_df, val_df, test_df = prepare_dataset(sample_size=sample_size)
    
    # 2. Build & save character tokenizer
    tokenizer = CharacterTokenizer(max_length=200)
    tok_path = "models/tokenizer.json"
    tokenizer.save(tok_path)
    print(f"Character tokenizer saved to {tok_path} (Vocabulary size: {tokenizer.vocab_size})", flush=True)
    
    # 3. Create PyTorch DataLoaders
    train_loader, val_loader, test_loader = get_dataloaders(train_df, val_df, test_df, tokenizer, batch_size=128)
    
    # 4. Train Proposed CNN-BiLSTM Model
    print("\n[1/3] Initializing and Training Proposed CNN-BiLSTM...", flush=True)
    cnn_bilstm = CNNBiLSTM(vocab_size=tokenizer.vocab_size, embed_dim=64, cnn_filters=128, lstm_hidden=64)
    cnn_bilstm, bilstm_history = train_torch_model(
        cnn_bilstm, train_loader, val_loader, epochs=epochs, lr=0.001, device=device, model_name="CNN-BiLSTM (Proposed)"
    )
    torch.save(cnn_bilstm.state_dict(), "models/cnn_bilstm_best.pt")
    print("Saved proposed model checkpoint to models/cnn_bilstm_best.pt", flush=True)
    
    # 5. Train Baseline CNN Model
    print("\n[2/3] Initializing and Training Baseline CNN...", flush=True)
    baseline_cnn = BaselineCNN(vocab_size=tokenizer.vocab_size, embed_dim=64, filters=128)
    baseline_cnn, cnn_history = train_torch_model(
        baseline_cnn, train_loader, val_loader, epochs=epochs, lr=0.001, device=device, model_name="Baseline CNN"
    )
    torch.save(baseline_cnn.state_dict(), "models/baseline_cnn_best.pt")
    print("Saved baseline CNN checkpoint to models/baseline_cnn_best.pt", flush=True)
    
    # 6. Train Baseline Logistic Regression
    print("\n[3/3] Training Baseline Logistic Regression (Lexical + Char N-grams)...", flush=True)
    lr_start = time.time()
    lr_pipeline = build_logistic_regression_pipeline()
    lr_pipeline.fit(train_df["url"].values, train_df["label"].values)
    joblib.dump(lr_pipeline, "models/baseline_lr.joblib")
    print(f"Baseline Logistic Regression trained in {time.time() - lr_start:.1f}s and saved to models/baseline_lr.joblib", flush=True)
    
    # 7. Save training history
    all_history = {
        "cnn_bilstm": bilstm_history,
        "baseline_cnn": cnn_history
    }
    with open("training/training_history.json", "w") as f:
        json.dump(all_history, f, indent=2)
        
    # 8. Plot training curves
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.plot(bilstm_history["train_loss"], label="Proposed Train Loss", color="#1976D2", linewidth=2)
    plt.plot(bilstm_history["val_loss"], label="Proposed Val Loss", color="#0D47A1", linestyle="--", linewidth=2)
    plt.plot(cnn_history["val_loss"], label="Baseline CNN Val Loss", color="#E65100", linestyle=":", linewidth=2)
    plt.title("Model Convergence: Cross-Entropy Loss", fontsize=12, fontweight="bold")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 2, 2)
    plt.plot([a * 100 for a in bilstm_history["train_acc"]], label="Proposed Train Acc", color="#388E3C", linewidth=2)
    plt.plot([a * 100 for a in bilstm_history["val_acc"]], label="Proposed Val Acc", color="#1B5E20", linestyle="--", linewidth=2)
    plt.plot([a * 100 for a in cnn_history["val_acc"]], label="Baseline CNN Val Acc", color="#F57C00", linestyle=":", linewidth=2)
    plt.title("Model Accuracy Progression (%)", fontsize=12, fontweight="bold")
    plt.xlabel("Epoch")
    plt.ylabel("Accuracy (%)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    os.makedirs("evaluation", exist_ok=True)
    plt.savefig("evaluation/training_curves.png", dpi=300)
    plt.close()
    print("Training curves saved to evaluation/training_curves.png", flush=True)

if __name__ == "__main__":
    main(sample_size=30000, epochs=5)
