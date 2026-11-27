import torch
import torch.nn as nn
import torch.nn.functional as F

class BaselineCNN(nn.Module):
    """
    Standard Character-level CNN Baseline model:
    Embedding -> Conv1D (filter=128, kernel=3) -> MaxPool -> Conv1D (filter=128, kernel=5) -> Global MaxPool -> Dense -> Output
    """
    def __init__(self, vocab_size=100, embed_dim=64, filters=128, dropout_p=0.3):
        super(BaselineCNN, self).__init__()
        self.embedding = nn.Embedding(num_embeddings=vocab_size, embedding_dim=embed_dim, padding_idx=0)
        self.conv1 = nn.Conv1d(embed_dim, filters, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm1d(filters)
        self.conv2 = nn.Conv1d(filters, filters, kernel_size=5, padding=2)
        self.bn2 = nn.BatchNorm1d(filters)
        self.pool = nn.MaxPool1d(2)
        
        self.dropout = nn.Dropout(dropout_p)
        self.fc1 = nn.Linear(filters, 64)
        self.fc2 = nn.Linear(64, 1)

    def forward(self, x):
        embedded = self.embedding(x).permute(0, 2, 1) # (B, embed_dim, L)
        c1 = F.relu(self.bn1(self.conv1(embedded)))
        p1 = self.pool(c1)
        c2 = F.relu(self.bn2(self.conv2(p1)))
        # Global max pooling
        pooled = F.adaptive_max_pool1d(c2, 1).squeeze(-1) # (B, filters)
        d1 = F.relu(self.fc1(self.dropout(pooled)))
        logits = self.fc2(self.dropout(d1)).squeeze(-1)
        return logits

