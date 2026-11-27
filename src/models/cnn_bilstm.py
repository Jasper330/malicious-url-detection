import torch
import torch.nn as nn
import torch.nn.functional as F

class CNNBiLSTM(nn.Module):
    """
    Proposed Architecture for Character-Level Malicious URL Detection:
    Embedding -> Conv1D Feature Extraction -> MaxPool -> BiLSTM Sequence Learning -> Dense -> Output
    
    Inspired by:
    - Zhou et al. (Scientific Reports, 2025): CSPPC and BiLSTM Framework for Malicious URL Detection.
    - Munaye et al. (Algorithms, 2025): Char2B Deep Learning Framework.
    """
    def __init__(self, vocab_size=100, embed_dim=64, cnn_filters=128, kernel_size=3, lstm_hidden=64, dropout_p=0.3):
        super(CNNBiLSTM, self).__init__()
        
        # 1. Character Embedding Layer
        self.embedding = nn.Embedding(num_embeddings=vocab_size, embedding_dim=embed_dim, padding_idx=0)
        
        # 2. 1D Convolutional Layer for Local Character N-gram Patterns
        self.conv1 = nn.Conv1d(
            in_channels=embed_dim,
            out_channels=cnn_filters,
            kernel_size=kernel_size,
            padding=kernel_size // 2
        )
        self.bn1 = nn.BatchNorm1d(cnn_filters)
        self.pool = nn.MaxPool1d(kernel_size=2)
        
        # 3. Bidirectional LSTM for Sequential Dependencies and Long-Range Context
        self.bilstm = nn.LSTM(
            input_size=cnn_filters,
            hidden_size=lstm_hidden,
            num_layers=1,
            batch_first=True,
            bidirectional=True
        )
        
        # 4. Dense Classification Head
        self.dropout = nn.Dropout(dropout_p)
        self.fc1 = nn.Linear(lstm_hidden * 2, 64)
        self.bn2 = nn.BatchNorm1d(64)
        self.fc2 = nn.Linear(64, 1)

    def forward(self, x):
        # x shape: (batch_size, seq_len)
        embedded = self.embedding(x)  # (batch_size, seq_len, embed_dim)
        
        # Conv1d expects (batch_size, in_channels, seq_len)
        conv_input = embedded.permute(0, 2, 1)
        conv_out = F.relu(self.bn1(self.conv1(conv_input)))
        pooled = self.pool(conv_out)  # (batch_size, cnn_filters, seq_len // 2)
        
        # BiLSTM expects (batch_size, seq_len, cnn_filters)
        lstm_input = pooled.permute(0, 2, 1)
        lstm_out, (hn, cn) = self.bilstm(lstm_input)
        
        # Concatenate forward and backward final hidden states
        # hn shape: (num_layers * 2, batch_size, lstm_hidden)
        hn_forward = hn[-2, :, :]
        hn_backward = hn[-1, :, :]
        context = torch.cat([hn_forward, hn_backward], dim=1)  # (batch_size, lstm_hidden * 2)
        
        # Dense classification
        dense = F.relu(self.bn2(self.fc1(self.dropout(context))))
        logits = self.fc2(self.dropout(dense)).squeeze(-1)  # (batch_size,)
        
        return logits

