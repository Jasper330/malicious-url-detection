# System Diagrams (Mermaid Formats)

## 1. System Architecture Diagram

```mermaid
flowchart TD
    subgraph UI ["Layer 7: User Interface & API Endpoints"]
        A1["URL Scanner (Single Input)"]
        A2["Batch URL Scanner (CSV Upload)"]
        A3["Model Dashboard & Metrics"]
        A4["FastAPI Asynchronous Gateway"]
    end

    subgraph Preprocessing ["Layer 1 & 2: Preprocessing & Character Tokenization"]
        B1["URL Cleaning & Sanitization"]
        B2["Character-Level Tokenizer (Vocab Size: 97)"]
        B3["Zero Padding & Truncation (Max Length: 200)"]
    end

    subgraph EmbeddingLayer ["Layer 3: Embedding Matrix"]
        C1["Character Embedding Layer (97 x 64 Continuous Vectors)"]
    end

    subgraph CNNLayer ["Layer 4: Local Feature Extraction"]
        D1["Conv1D (128 Filters, Kernel Size=3, Stride=1)"]
        D2["Batch Normalization + ReLU Activation"]
        D3["1D Max-Pooling (kernel_size=2)"]
    end

    subgraph BiLSTMLayer ["Layer 5: Sequence Modeling"]
        E1["Forward LSTM (Hidden Size: 64)"]
        E2["Backward LSTM (Hidden Size: 64)"]
        E3["Concatenated Context Vector (Dimension: 128)"]
    end

    subgraph ClassificationLayer ["Layer 6: Dense Classification & Heuristics"]
        F1["Dense Layer (128 -> 64, ReLU) + Dropout(0.3)"]
        F2["Output Layer (64 -> 1, Sigmoid Activation)"]
        F3["Risk Tier & Explainability Engine"]
    end

    A1 --> A4
    A2 --> A4
    A4 --> B1
    B1 --> B2 --> B3 --> C1 --> D1 --> D2 --> D3
    D3 --> E1 & E2
    E1 & E2 --> E3 --> F1 --> F2 --> F3
    F3 --> A4
```

## 2. Data Flow Diagram (DFD Level 1)

```mermaid
flowchart LR
    User(["Client / User"])
    P1["1.0 URL Input & Validation"]
    P2["2.0 Tokenization & Sequence Encoding"]
    P3["3.0 CNN Feature Extraction"]
    P4["4.0 BiLSTM Context Modeling"]
    P5["5.0 Classification & Risk Scoring"]
    P6["6.0 Result & Explanation Generation"]
    D1[("D1: Trained CNN-BiLSTM Weights")]
    D2[("D2: Character Vocabulary Mapping")]

    User -->|"Raw URL / CSV"| P1
    P1 -->|"Validated URL String"| P2
    D2 -.->|"Lookup Indices"| P2
    P2 -->|"Padded Tensor (200)"| P3
    P3 -->|"Local N-Gram Feature Maps"| P4
    D1 -.->|"Model Parameters"| P3 & P4 & P5
    P4 -->|"Sequence Context Vector"| P5
    P5 -->|"Probability & Logits"| P6
    P6 -->|"Classification Report & Risk Level"| User
```

## 3. UML Class Diagram

```mermaid
classDiagram
    class CharacterTokenizer {
        +int max_length
        +int pad_idx
        +int unk_idx
        +dict char2idx
        +dict idx2char
        +int vocab_size
        +clean_url(url: str) str
        +encode(url: str) list~int~
        +decode(indices: list) str
        +save(filepath: str)
        +load(filepath: str) CharacterTokenizer
    }

    class URLDataset {
        +list urls
        +list labels
        +CharacterTokenizer tokenizer
        +__len__() int
        +__getitem__(idx: int) dict
    }

    class CNNBiLSTM {
        -Embedding embedding
        -Conv1d conv1
        -BatchNorm1d bn1
        -MaxPool1d pool
        -LSTM bilstm
        -Linear fc1
        -BatchNorm1d bn2
        -Linear fc2
        +forward(x: Tensor) Tensor
    }

    class BaselineCNN {
        -Embedding embedding
        -Conv1d conv1
        -Conv1d conv2
        -Linear fc1, fc2
        +forward(x: Tensor) Tensor
    }

    class MaliciousURLPredictor {
        -CharacterTokenizer tokenizer
        -CNNBiLSTM model
        -device torch.device
        +predict_one(url: str) dict
        +predict_batch(urls: list) list
        -_extract_heuristics(url: str) dict
    }

    class FastAPIApp {
        -MaliciousURLPredictor predictor
        +get_index()
        +scan_url(req)
        +batch_scan(file)
        +model_info()
    }

    CharacterTokenizer <-- URLDataset
    CharacterTokenizer <-- MaliciousURLPredictor
    CNNBiLSTM <-- MaliciousURLPredictor
    MaliciousURLPredictor <-- FastAPIApp
```

## 4. UML Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor User as Client / Browser
    participant API as FastAPI Backend
    participant Pipe as MaliciousURLPredictor
    participant Tok as CharacterTokenizer
    participant Model as CNNBiLSTM (PyTorch)
    participant Engine as Heuristic Engine

    User->>API: POST /api/scan { "url": "http://..." }
    API->>Pipe: predict_one(url)
    Pipe->>Tok: clean_url(url)
    Pipe->>Tok: encode(cleaned_url)
    Tok-->>Pipe: padded_indices (len=200)
    Pipe->>Model: forward(input_tensor)
    Model-->>Pipe: sigmoid probability (e.g. 0.984)
    Pipe->>Engine: _extract_heuristics(url)
    Engine-->>Pipe: entropy, dots, IP, tokens
    Pipe-->>API: { prediction, confidence, risk_level, heuristics }
    API-->>User: 200 OK JSON (Formatted Card Response)
```

## 5. UML State Chart Diagram

```mermaid
stateDiagram-v2
    [*] --> Idle: Application Ready
    Idle --> Validating: URL Submitted
    Validating --> Rejected: Invalid / Empty String
    Rejected --> Idle: Error Displayed
    Validating --> Tokenizing: URL Accepted
    Tokenizing --> Embedding: Encoded to Indices [200]
    Embedding --> Convolution: Matrix (200 x 64)
    Convolution --> BiLSTM: Local N-gram Features
    BiLSTM --> DenseClassification: Context Vector (128)
    DenseClassification --> RiskEvaluation: Probability Generated
    RiskEvaluation --> ResultReady: Assign Critical / High / Moderate / Clean
    ResultReady --> Idle: Response Rendered to User
```

## 6. UML Activity Diagram

```mermaid
flowchart TD
    Start([User Initiates Scan]) --> Choice{Scan Mode?}
    Choice -->|Single URL| InSingle[Enter URL in Input Field]
    Choice -->|Batch CSV| InBatch[Upload CSV with 'url' Column]
    
    InSingle --> Val{Valid Syntax?}
    Val -->|No| Err[Display Validation Error] --> EndSingle([End])
    Val -->|Yes| Clean[Normalize & Clean URL]
    
    InBatch --> ParseCSV[Parse CSV Rows] --> Clean
    
    Clean --> Tok[Character-Level Tokenization & Padding]
    Tok --> Emb[Character Embedding Layer]
    Emb --> CNN[1D Convolution & Max Pooling]
    CNN --> LSTM[BiLSTM Bidirectional Sequence Pass]
    LSTM --> Dense[Dense Layer + Sigmoid Activation]
    Dense --> Prob[Compute Malicious Probability P]
    
    Prob --> Threshold{P >= 0.50?}
    Threshold -->|Yes| Malicious[Classify as MALICIOUS]
    Threshold -->|No| Legitimate[Classify as LEGITIMATE]
    
    Malicious --> ScoreMal[Evaluate Risk: High / Critical]
    Legitimate --> ScoreLeg[Evaluate Risk: Safe / Low]
    
    ScoreMal --> Heuristics[Extract Lexical Entropy & Tokens]
    ScoreLeg --> Heuristics
    
    Heuristics --> Render[Display Prediction Badge, Confidence Bar & Heuristic Details]
    Render --> Done([Completed])
```

