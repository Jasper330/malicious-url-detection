import os
import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from sklearn.model_selection import train_test_split
from src.preprocessing.tokenizer import CharacterTokenizer

class URLDataset(Dataset):
    """PyTorch Dataset for Character-Level URL sequences."""
    def __init__(self, urls, labels, tokenizer: CharacterTokenizer):
        self.urls = urls
        self.labels = labels
        self.tokenizer = tokenizer

    def __len__(self):
        return len(self.urls)

    def __getitem__(self, idx):
        url = self.urls[idx]
        label = self.labels[idx]
        encoded = self.tokenizer.encode(url)
        return {
            "input_ids": torch.tensor(encoded, dtype=torch.long),
            "label": torch.tensor(label, dtype=torch.float32),
            "url": url
        }

def prepare_dataset(
    raw_path="data/raw/malicious_phish.csv",
    output_dir="data/processed",
    sample_size=40000,
    random_state=42
):
    """
    Load raw Kaggle dataset, create binary labels (0: Benign, 1: Malicious),
    extract a balanced stratified subset for efficient, robust training,
    and split into Train (80%), Val (10%), and Test (10%) sets.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    train_path = os.path.join(output_dir, "train.csv")
    val_path = os.path.join(output_dir, "val.csv")
    test_path = os.path.join(output_dir, "test.csv")
    
    if os.path.exists(train_path) and os.path.exists(val_path) and os.path.exists(test_path):
        print(f"Processed splits already exist in {output_dir}")
        train_df = pd.read_csv(train_path)
        val_df = pd.read_csv(val_path)
        test_df = pd.read_csv(test_path)
        return train_df, val_df, test_df
    
    print(f"Loading raw dataset from {raw_path}...")
    df = pd.read_csv(raw_path)
    df = df.dropna().drop_duplicates(subset=["url"]).reset_index(drop=True)
    
    # Normalize URL representation to remove protocol bias
    tok = CharacterTokenizer()
    df["url"] = df["url"].apply(tok.clean_url)
    df = df[df["url"].str.len() > 3].drop_duplicates(subset=["url"]).reset_index(drop=True)
    
    # Binary target: 0 for benign, 1 for malicious (phishing, malware, defacement)
    df["label"] = df["type"].apply(lambda t: 0 if t.strip().lower() == "benign" else 1)
    
    print(f"Total clean URLs: {len(df)}")
    print("Class counts across raw data:\n", df["label"].value_counts())
    
    # Stratified balanced sampling
    if sample_size and sample_size < len(df):
        half_sample = sample_size // 2
        benign_df = df[df["label"] == 0].sample(n=min(half_sample, len(df[df["label"] == 0])), random_state=random_state)
        
        # Sample malicious proportionally from sub-types
        mal_df = df[df["label"] == 1]
        mal_sample = mal_df.sample(n=min(half_sample, len(mal_df)), random_state=random_state)
        
        df = pd.concat([benign_df, mal_sample]).sample(frac=1.0, random_state=random_state).reset_index(drop=True)
        print(f"Stratified sample prepared with {len(df)} URLs (50% Benign, 50% Malicious)")
        print("Subtype breakdown in sample:\n", df["type"].value_counts())

    # Stratified train (80%), val (10%), test (10%)
    train_df, temp_df = train_test_split(df, test_size=0.20, random_state=random_state, stratify=df["label"])
    val_df, test_df = train_test_split(temp_df, test_size=0.50, random_state=random_state, stratify=temp_df["label"])
    
    train_df.to_csv(train_path, index=False)
    val_df.to_csv(val_path, index=False)
    test_df.to_csv(test_path, index=False)
    
    print(f"Saved Train: {len(train_df)}, Val: {len(val_df)}, Test: {len(test_df)}")
    return train_df, val_df, test_df

def get_dataloaders(train_df, val_df, test_df, tokenizer: CharacterTokenizer, batch_size=128):
    """Create PyTorch DataLoaders for train, val, and test splits."""
    train_dataset = URLDataset(train_df["url"].values, train_df["label"].values, tokenizer)
    val_dataset = URLDataset(val_df["url"].values, val_df["label"].values, tokenizer)
    test_dataset = URLDataset(test_df["url"].values, test_df["label"].values, tokenizer)
    
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)
    
    return train_loader, val_loader, test_loader
