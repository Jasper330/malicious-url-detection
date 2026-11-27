import os
import sys
import json
import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, roc_curve
)
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.preprocessing.tokenizer import CharacterTokenizer
from src.preprocessing.data_loader import URLDataset
from src.models.cnn_bilstm import CNNBiLSTM
from src.models.baseline_cnn import BaselineCNN
from torch.utils.data import DataLoader

def evaluate_torch_model(model, dataloader, device="cpu"):
    model.eval()
    all_preds = []
    all_probs = []
    all_targets = []
    
    with torch.no_grad():
        for batch in dataloader:
            x = batch["input_ids"].to(device)
            y = batch["label"].to(device)
            logits = model(x)
            probs = torch.sigmoid(logits).cpu().numpy()
            preds = (probs >= 0.5).astype(int)
            
            all_probs.extend(probs)
            all_preds.extend(preds)
            all_targets.extend(y.cpu().numpy().astype(int))
            
    return np.array(all_targets), np.array(all_preds), np.array(all_probs)

def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Evaluating models on compute device: {device}...")
    
    # Load test set
    test_csv = "data/processed/test.csv"
    if not os.path.exists(test_csv):
        raise FileNotFoundError(f"Missing {test_csv}. Please run training first.")
    test_df = pd.read_csv(test_csv)
    y_true = test_df["label"].values
    
    # Load tokenizer
    tokenizer = CharacterTokenizer.load("models/tokenizer.json")
    test_dataset = URLDataset(test_df["url"].values, test_df["label"].values, tokenizer)
    test_loader = DataLoader(test_dataset, batch_size=128, shuffle=False)
    
    # 1. Proposed CNN-BiLSTM
    cnn_bilstm = CNNBiLSTM(vocab_size=tokenizer.vocab_size, embed_dim=64, cnn_filters=128, lstm_hidden=64)
    cnn_bilstm.load_state_dict(torch.load("models/cnn_bilstm_best.pt", map_location=device, weights_only=True))
    cnn_bilstm.to(device)
    y_test_bilstm, y_pred_bilstm, y_prob_bilstm = evaluate_torch_model(cnn_bilstm, test_loader, device=device)
    
    # 2. Baseline CNN
    baseline_cnn = BaselineCNN(vocab_size=tokenizer.vocab_size, embed_dim=64, filters=128)
    baseline_cnn.load_state_dict(torch.load("models/baseline_cnn_best.pt", map_location=device, weights_only=True))
    baseline_cnn.to(device)
    _, y_pred_cnn, y_prob_cnn = evaluate_torch_model(baseline_cnn, test_loader, device=device)
    
    # 3. Baseline Logistic Regression
    lr_pipeline = joblib.load("models/baseline_lr.joblib")
    y_prob_lr = lr_pipeline.predict_proba(test_df["url"].values)[:, 1]
    y_pred_lr = (y_prob_lr >= 0.5).astype(int)
    
    # Compute metrics
    models_dict = {
        "Baseline Logistic Regression": (y_pred_lr, y_prob_lr),
        "Baseline CNN": (y_pred_cnn, y_prob_cnn),
        "Proposed CNN-BiLSTM": (y_pred_bilstm, y_prob_bilstm)
    }
    
    results = {}
    summary_rows = []
    
    for name, (preds, probs) in models_dict.items():
        acc = float(accuracy_score(y_true, preds))
        prec = float(precision_score(y_true, preds))
        rec = float(recall_score(y_true, preds))
        f1 = float(f1_score(y_true, preds))
        auc = float(roc_auc_score(y_true, probs))
        cm = confusion_matrix(y_true, preds).tolist()
        
        results[name] = {
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1,
            "roc_auc": auc,
            "confusion_matrix": cm
        }
        summary_rows.append({
            "Model": name,
            "Accuracy": f"{acc * 100:.2f}%",
            "Precision": f"{prec * 100:.2f}%",
            "Recall": f"{rec * 100:.2f}%",
            "F1-Score": f"{f1 * 100:.2f}%",
            "ROC-AUC": f"{auc:.4f}"
        })
        print(f"\n{name} Results:")
        print(f"  Accuracy : {acc * 100:.2f}%")
        print(f"  Precision: {prec * 100:.2f}%")
        print(f"  Recall   : {rec * 100:.2f}%")
        print(f"  F1-Score : {f1 * 100:.2f}%")
        print(f"  ROC-AUC  : {auc:.4f}")
        print(f"  Confusion Matrix: {cm}")

    # Save metrics JSON & CSV
    os.makedirs("evaluation", exist_ok=True)
    with open("evaluation/metrics.json", "w") as f:
        json.dump(results, f, indent=2)
    pd.DataFrame(summary_rows).to_csv("evaluation/metrics_summary.csv", index=False)
    print("\nSaved evaluation metrics to evaluation/metrics.json and evaluation/metrics_summary.csv")

    # Generate Confusion Matrix Figure (Proposed Model)
    cm_prop = np.array(results["Proposed CNN-BiLSTM"]["confusion_matrix"])
    plt.figure(figsize=(6, 5))
    plt.imshow(cm_prop, interpolation='nearest', cmap=plt.cm.Blues)
    plt.title("Confusion Matrix: Proposed CNN-BiLSTM", fontsize=12, fontweight='bold', pad=12)
    plt.colorbar()
    tick_marks = np.arange(2)
    plt.xticks(tick_marks, ['Legitimate (0)', 'Malicious (1)'], fontsize=10)
    plt.yticks(tick_marks, ['Legitimate (0)', 'Malicious (1)'], fontsize=10)
    
    thresh = cm_prop.max() / 2.
    for i in range(cm_prop.shape[0]):
        for j in range(cm_prop.shape[1]):
            plt.text(j, i, format(cm_prop[i, j], 'd'),
                     horizontalalignment="center",
                     color="white" if cm_prop[i, j] > thresh else "black",
                     fontsize=14, fontweight="bold")
    plt.ylabel('Ground Truth Label', fontsize=11)
    plt.xlabel('Predicted Label', fontsize=11)
    plt.tight_layout()
    plt.savefig("evaluation/confusion_matrix.png", dpi=300)
    plt.close()

    # Generate ROC Curves Comparison Figure
    plt.figure(figsize=(7, 6))
    colors = {"Baseline Logistic Regression": "#757575", "Baseline CNN": "#FB8C00", "Proposed CNN-BiLSTM": "#1E88E5"}
    styles = {"Baseline Logistic Regression": ":", "Baseline CNN": "--", "Proposed CNN-BiLSTM": "-"}
    
    for name, (preds, probs) in models_dict.items():
        fpr, tpr, _ = roc_curve(y_true, probs)
        auc_val = results[name]["roc_auc"]
        plt.plot(fpr, tpr, color=colors[name], linestyle=styles[name], linewidth=2.5,
                 label=f"{name} (AUC = {auc_val:.4f})")
                 
    plt.plot([0, 1], [0, 1], color='navy', linestyle='--', alpha=0.5, label='Random Chance')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate (FPR)', fontsize=11)
    plt.ylabel('True Positive Rate (TPR / Recall)', fontsize=11)
    plt.title('Receiver Operating Characteristic (ROC) Comparison', fontsize=12, fontweight='bold')
    plt.legend(loc="lower right", fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("evaluation/roc_curves.png", dpi=300)
    plt.close()

    # Generate Model Comparison Bar Chart
    plt.figure(figsize=(9, 5))
    metrics_names = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
    x = np.arange(len(metrics_names))
    width = 0.25
    
    for i, (name, res) in enumerate(results.items()):
        values = [res["accuracy"] * 100, res["precision"] * 100, res["recall"] * 100, res["f1_score"] * 100]
        plt.bar(x + (i - 1) * width, values, width, label=name, color=['#9E9E9E', '#FFB74D', '#42A5F5'][i])
        for idx, val in enumerate(values):
            plt.text(x[idx] + (i - 1) * width, val + 1, f"{val:.1f}%", ha='center', fontsize=8, fontweight='bold')
            
    plt.ylabel('Percentage (%)', fontsize=11)
    plt.title('Model Benchmark Comparison Across Evaluation Metrics', fontsize=12, fontweight='bold')
    plt.xticks(x, metrics_names, fontsize=11)
    plt.ylim([70, 105])
    plt.legend(loc='lower right', fontsize=9)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig("evaluation/model_comparison.png", dpi=300)
    plt.close()
    print("Generated evaluation plots in evaluation/ (confusion_matrix.png, roc_curves.png, model_comparison.png)")

if __name__ == "__main__":
    main()

