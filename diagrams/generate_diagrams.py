import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("diagrams", exist_ok=True)

def draw_system_architecture():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.axis('off')
    
    # Layer boxes
    boxes = [
        ("Layer 1: Input & URL Preprocessing", "Raw URL / Batch CSV -> URL Decoding & Sanitization -> Regex Stripping", "#E3F2FD", "#1565C0"),
        ("Layer 2: Character-Level Tokenization", "Printable ASCII Vocabulary (97 tokens) -> Index Mapping -> Padding / Truncation (Max Len: 200)", "#E8F5E9", "#2E7D32"),
        ("Layer 3: Character Embedding Matrix", "Trainable Embedding Matrix (97 x 64) -> Dense Continuous Vector Representation", "#FFF3E0", "#E65100"),
        ("Layer 4: Local Feature Extraction (CNN)", "Conv1D (128 Filters, Kernel Size=3, Stride=1, ReLU) -> BatchNorm1d -> MaxPool1D (k=2)", "#F3E5F5", "#7B1FA2"),
        ("Layer 5: Sequential Dependency Learning (BiLSTM)", "Bidirectional LSTM (Hidden Size=64, 1 Layer) -> Forward & Backward Context Concatenation (Dim: 128)", "#E0F2F1", "#00695C"),
        ("Layer 6: Dense Classification & Heuristics", "Dense(128->64, ReLU) -> Dropout(0.3) -> Dense(64->1) -> Sigmoid -> Risk Tier Engine", "#FCE4EC", "#C2185B"),
        ("Layer 7: User Interface & API Endpoints", "FastAPI Asynchronous Backend -> URL Scanner, Batch CSV Upload, Model Dashboard, REST API", "#ECEFF1", "#37474F")
    ]
    
    y = 0.88
    h = 0.08
    for i, (title, desc, bg, border) in enumerate(boxes):
        rect = patches.FancyBboxPatch((0.08, y - h), 0.84, h, boxstyle="round,pad=0.02,rounding_size=0.015",
                                      facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(rect)
        ax.text(0.5, y - 0.025, title, ha='center', va='center', fontsize=11, fontweight='bold', color=border)
        ax.text(0.5, y - 0.060, desc, ha='center', va='center', fontsize=8.5, color='#333333')
        
        if i < len(boxes) - 1:
            ax.annotate('', xy=(0.5, y - h - 0.035), xytext=(0.5, y - h - 0.005),
                        arrowprops=dict(facecolor='#424242', edgecolor='#424242', width=1.5, headwidth=6, headlength=6))
            y -= 0.125

    plt.title("System Architecture: Deep Learning Malicious URL Detection", fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/system_architecture.png", dpi=300, bbox_inches='tight')
    plt.close()

def draw_dfd():
    fig, ax = plt.subplots(figsize=(10, 7), dpi=300)
    ax.axis('off')
    
    # DFD Elements
    elements = [
        ("User / Client", (0.05, 0.45), "#BBDEFB", "#0D47A1", "entity"),
        ("1.0 Input Validation", (0.28, 0.70), "#C8E6C9", "#1B5E20", "process"),
        ("2.0 Tokenization & Encoding", (0.50, 0.70), "#FFE0B2", "#E65100", "process"),
        ("3.0 Deep Feature Extraction", (0.72, 0.70), "#E1BEE7", "#4A148C", "process"),
        ("4.0 Sequence Learning (BiLSTM)", (0.72, 0.25), "#B2DFDB", "#004D40", "process"),
        ("5.0 Risk Scoring & Heuristics", (0.50, 0.25), "#F8BBD0", "#880E4F", "process"),
        ("6.0 Results Presentation", (0.28, 0.25), "#D7CCC8", "#3E2723", "process"),
        ("D1: Model & Weights", (0.90, 0.48), "#FFF9C4", "#F57F17", "store"),
        ("D2: Benchmark Dataset", (0.50, 0.92), "#CFD8DC", "#263238", "store")
    ]
    
    for name, (x, y), bg, border, shape in elements:
        if shape == "entity":
            rect = patches.Rectangle((x, y), 0.14, 0.10, facecolor=bg, edgecolor=border, linewidth=2)
            ax.add_patch(rect)
            ax.text(x + 0.07, y + 0.05, name, ha='center', va='center', fontsize=9, fontweight='bold', color=border)
        elif shape == "process":
            circle = patches.FancyBboxPatch((x, y), 0.16, 0.09, boxstyle="round,pad=0.02,rounding_size=0.03",
                                           facecolor=bg, edgecolor=border, linewidth=2)
            ax.add_patch(circle)
            ax.text(x + 0.08, y + 0.045, name, ha='center', va='center', fontsize=8.5, fontweight='bold', color=border)
        elif shape == "store":
            rect = patches.Rectangle((x, y), 0.16, 0.06, facecolor=bg, edgecolor=border, linewidth=1.5, linestyle="--")
            ax.add_patch(rect)
            ax.text(x + 0.08, y + 0.03, name, ha='center', va='center', fontsize=8, fontweight='bold', color=border)

    # Connections
    arrows = [
        ((0.19, 0.52), (0.28, 0.72), "Raw URL"),
        ((0.44, 0.74), (0.50, 0.74), "Cleaned URL"),
        ((0.66, 0.74), (0.72, 0.74), "Token IDs"),
        ((0.80, 0.70), (0.80, 0.34), "Local Features"),
        ((0.72, 0.29), (0.66, 0.29), "Context Vector"),
        ((0.50, 0.29), (0.44, 0.29), "Probability & Risk"),
        ((0.28, 0.29), (0.16, 0.45), "Classification Report"),
        ((0.90, 0.51), (0.85, 0.70), "Weights"),
        ((0.58, 0.92), (0.58, 0.79), "Preprocessed Vocab")
    ]
    for p1, p2, txt in arrows:
        ax.annotate(txt, xy=p2, xytext=p1,
                    arrowprops=dict(facecolor='#455A64', edgecolor='#455A64', width=1, headwidth=5, headlength=5),
                    fontsize=7, ha='center', color='#37474F')

    plt.title("Data Flow Diagram (DFD Level 1): Malicious URL Pipeline", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/data_flow_diagram.png", dpi=300, bbox_inches='tight')
    plt.close()

def draw_uml_class():
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=300)
    ax.axis('off')
    
    classes = [
        ("CharacterTokenizer", 0.05, 0.60, 0.26, 0.32, [
            "+ max_length: int",
            "+ pad_idx: int = 0",
            "+ unk_idx: int = 1",
            "+ char2idx: dict",
            "+ vocab_size: int"
        ], [
            "+ clean_url(url: str): str",
            "+ encode(url: str): list",
            "+ decode(indices: list): str",
            "+ save(path: str)",
            "+ load(path: str): Tokenizer"
        ]),
        ("CNNBiLSTM (nn.Module)", 0.37, 0.60, 0.28, 0.32, [
            "- embedding: nn.Embedding",
            "- conv1: nn.Conv1d",
            "- bn1: nn.BatchNorm1d",
            "- pool: nn.MaxPool1d",
            "- bilstm: nn.LSTM",
            "- fc1, fc2: nn.Linear"
        ], [
            "+ forward(x: Tensor): Tensor",
            "+ extract_features(x): Tensor"
        ]),
        ("URLDataset (Dataset)", 0.70, 0.60, 0.26, 0.32, [
            "+ urls: list[str]",
            "+ labels: list[int]",
            "+ tokenizer: Tokenizer"
        ], [
            "+ __len__(): int",
            "+ __getitem__(idx): dict"
        ]),
        ("MaliciousURLPredictor", 0.18, 0.12, 0.30, 0.34, [
            "- tokenizer: CharacterTokenizer",
            "- model: CNNBiLSTM",
            "- device: torch.device"
        ], [
            "+ predict_one(url: str): dict",
            "+ predict_batch(urls: list): list",
            "- _extract_heuristics(url): dict"
        ]),
        ("FastAPIApplication", 0.56, 0.12, 0.30, 0.34, [
            "- predictor: MaliciousURLPredictor",
            "- static_dir: str",
            "- templates_dir: str"
        ], [
            "+ get_index(): HTMLResponse",
            "+ scan_single_url(req): JSON",
            "+ scan_batch_csv(file): File",
            "+ get_model_info(): JSON"
        ])
    ]
    
    for name, x, y, w, h, attrs, methods in classes:
        rect = patches.Rectangle((x, y), w, h, facecolor="#F8F9FA", edgecolor="#212121", linewidth=1.5)
        ax.add_patch(rect)
        # Header box
        header = patches.Rectangle((x, y + h - 0.06), w, 0.06, facecolor="#E0E0E0", edgecolor="#212121", linewidth=1.5)
        ax.add_patch(header)
        ax.text(x + w/2, y + h - 0.03, name, ha='center', va='center', fontsize=8.5, fontweight='bold')
        
        # Attributes
        curr_y = y + h - 0.08
        for attr in attrs:
            ax.text(x + 0.01, curr_y, attr, fontsize=7, color="#212121", family="monospace")
            curr_y -= 0.025
            
        # Divider line
        ax.plot([x, x + w], [curr_y, curr_y], color="#212121", linewidth=1)
        curr_y -= 0.02
        
        # Methods
        for m in methods:
            ax.text(x + 0.01, curr_y, m, fontsize=7, color="#0D47A1", family="monospace")
            curr_y -= 0.025

    # Relationships
    ax.annotate('uses', xy=(0.33, 0.35), xytext=(0.20, 0.60),
                arrowprops=dict(facecolor='black', edgecolor='black', width=1, headwidth=4, headlength=4, linestyle="--"),
                fontsize=7)
    ax.annotate('uses', xy=(0.38, 0.40), xytext=(0.45, 0.60),
                arrowprops=dict(facecolor='black', edgecolor='black', width=1, headwidth=4, headlength=4, linestyle="--"),
                fontsize=7)
    ax.annotate('delegates to', xy=(0.56, 0.28), xytext=(0.48, 0.28),
                arrowprops=dict(facecolor='black', edgecolor='black', width=1, headwidth=4, headlength=4),
                fontsize=7)

    plt.title("UML Class Diagram: Core Detection System", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/uml_class_diagram.png", dpi=300, bbox_inches='tight')
    plt.close()

def draw_uml_sequence():
    fig, ax = plt.subplots(figsize=(9, 7), dpi=300)
    ax.axis('off')
    
    actors = [("Client / Browser", 0.12), ("FastAPI Server", 0.34), ("Predictor Pipeline", 0.56),
              ("Tokenizer", 0.74), ("CNN-BiLSTM Model", 0.90)]
              
    for name, x in actors:
        # Actor box
        rect = patches.FancyBboxPatch((x - 0.07, 0.88), 0.14, 0.06, boxstyle="round,pad=0.01",
                                      facecolor="#E3F2FD", edgecolor="#1565C0", linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x, 0.91, name, ha='center', va='center', fontsize=8, fontweight='bold')
        # Lifeline
        ax.plot([x, x], [0.10, 0.88], linestyle="--", color="#9E9E9E", linewidth=1.2)

    messages = [
        (0.12, 0.34, 0.82, "1. POST /api/scan {url}", True),
        (0.34, 0.56, 0.74, "2. predict_one(url)", True),
        (0.56, 0.74, 0.66, "3. clean_url() & encode()", True),
        (0.74, 0.56, 0.58, "4. return token_ids (200-dim)", False),
        (0.56, 0.90, 0.50, "5. forward(token_tensor)", True),
        (0.90, 0.56, 0.42, "6. return sigmoid logits", False),
        (0.56, 0.56, 0.34, "7. _extract_heuristics()", True),
        (0.56, 0.34, 0.26, "8. return prediction & risk payload", False),
        (0.34, 0.12, 0.18, "9. 200 OK JSON {label, confidence, risk}", False)
    ]
    
    for x1, x2, y, txt, is_call in messages:
        if x1 == x2:
            # Self call
            ax.annotate(txt, xy=(x1 + 0.01, y - 0.02), xytext=(x1 + 0.08, y),
                        arrowprops=dict(facecolor="#2E7D32", edgecolor="#2E7D32", width=1, headwidth=4, headlength=4),
                        fontsize=7, color="#2E7D32")
        else:
            style = "-" if is_call else "--"
            color = "#0D47A1" if is_call else "#C2185B"
            ax.annotate('', xy=(x2, y), xytext=(x1, y),
                        arrowprops=dict(facecolor=color, edgecolor=color, width=1, headwidth=5, headlength=5, linestyle=style))
            ax.text((x1 + x2)/2, y + 0.015, txt, ha='center', fontsize=7, color=color, fontweight='bold')

    plt.title("UML Sequence Diagram: URL Inference & Risk Assessment Flow", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/uml_sequence_diagram.png", dpi=300, bbox_inches='tight')
    plt.close()

def draw_uml_state():
    fig, ax = plt.subplots(figsize=(9, 6.5), dpi=300)
    ax.axis('off')
    
    states = [
        ("Idle", 0.08, 0.45, "#ECEFF1", "#455A64"),
        ("URL Validation", 0.28, 0.45, "#E1F5FE", "#0288D1"),
        ("Tokenizing", 0.48, 0.70, "#E8F8F5", "#00897B"),
        ("Feature Extraction\n(Conv1D)", 0.68, 0.70, "#FFF8E1", "#FFA000"),
        ("Sequence Modeling\n(BiLSTM)", 0.68, 0.25, "#EDE7F6", "#5E35B1"),
        ("Classification\n& Risk Scoring", 0.48, 0.25, "#FCE4EC", "#D81B60"),
        ("Result Displayed", 0.28, 0.10, "#E8F5E9", "#43A047")
    ]
    
    for name, x, y, bg, border in states:
        box = patches.FancyBboxPatch((x, y), 0.16, 0.10, boxstyle="round,pad=0.02,rounding_size=0.02",
                                    facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(box)
        ax.text(x + 0.08, y + 0.05, name, ha='center', va='center', fontsize=8, fontweight='bold', color=border)

    transitions = [
        ((0.24, 0.50), (0.28, 0.50), "Input received"),
        ((0.36, 0.55), (0.48, 0.73), "Valid syntax"),
        ((0.64, 0.75), (0.68, 0.75), "Padded vector"),
        ((0.76, 0.70), (0.76, 0.35), "N-gram maps"),
        ((0.68, 0.30), (0.64, 0.30), "Context vector"),
        ((0.48, 0.30), (0.36, 0.20), "Sigmoid confidence"),
        ((0.28, 0.15), (0.16, 0.45), "Reset / Next scan")
    ]
    
    for p1, p2, txt in transitions:
        ax.annotate(txt, xy=p2, xytext=p1,
                    arrowprops=dict(facecolor='#37474F', edgecolor='#37474F', width=1, headwidth=4, headlength=4),
                    fontsize=7, ha='center', color='#263238')

    plt.title("UML State Chart Diagram: URL Detection Life Cycle", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/uml_state_chart.png", dpi=300, bbox_inches='tight')
    plt.close()

def draw_uml_activity():
    fig, ax = plt.subplots(figsize=(9, 8), dpi=300)
    ax.axis('off')
    
    # Activity Nodes
    nodes = [
        ("Start", 0.45, 0.92, "circle", "#2E7D32"),
        ("Select Mode (Single / Batch)", 0.35, 0.82, "box", "#BBDEFB"),
        ("Single URL Input", 0.18, 0.70, "box", "#E1F5FE"),
        ("Upload CSV File", 0.62, 0.70, "box", "#E1F5FE"),
        ("Validate URL Format", 0.18, 0.58, "box", "#C8E6C9"),
        ("Sanitize & Char Tokenize", 0.40, 0.46, "box", "#FFE0B2"),
        ("Extract Conv1D N-grams", 0.40, 0.35, "box", "#E1BEE7"),
        ("BiLSTM Bidirectional Pass", 0.40, 0.24, "box", "#B2DFDB"),
        ("Compute Sigmoid Probability", 0.40, 0.14, "box", "#F8BBD0"),
        ("Probability >= 0.50?", 0.42, 0.05, "diamond", "#FFF9C4"),
        ("Flag as Malicious", 0.18, 0.04, "box", "#FFCDD2"),
        ("Flag as Legitimate", 0.68, 0.04, "box", "#C8E6C9")
    ]
    
    for item in nodes:
        name, x, y, shape, color = item
        if shape == "circle":
            c = patches.Circle((x + 0.05, y + 0.03), 0.025, facecolor=color, edgecolor="#1B5E20", linewidth=2)
            ax.add_patch(c)
        elif shape == "diamond":
            diamond = patches.RegularPolygon((x + 0.08, y + 0.04), numVertices=4, radius=0.06,
                                             facecolor=color, edgecolor="#F57F17", linewidth=1.5)
            ax.add_patch(diamond)
            ax.text(x + 0.08, y + 0.04, name, ha='center', va='center', fontsize=7, fontweight='bold')
        else:
            box = patches.FancyBboxPatch((x, y), 0.20, 0.06, boxstyle="round,pad=0.01",
                                         facecolor=color, edgecolor="#424242", linewidth=1.5)
            ax.add_patch(box)
            ax.text(x + 0.10, y + 0.03, name, ha='center', va='center', fontsize=7.5, fontweight='bold')

    # Flow lines
    flows = [
        ((0.50, 0.92), (0.45, 0.88)),
        ((0.40, 0.82), (0.28, 0.76)),
        ((0.50, 0.82), (0.72, 0.76)),
        ((0.28, 0.70), (0.28, 0.64)),
        ((0.28, 0.58), (0.42, 0.52)),
        ((0.72, 0.70), (0.58, 0.52)),
        ((0.50, 0.46), (0.50, 0.41)),
        ((0.50, 0.35), (0.50, 0.30)),
        ((0.50, 0.24), (0.50, 0.20)),
        ((0.50, 0.14), (0.50, 0.11)),
        ((0.44, 0.07), (0.38, 0.07)),
        ((0.56, 0.07), (0.68, 0.07))
    ]
    for p1, p2 in flows:
        ax.annotate('', xy=p2, xytext=p1,
                    arrowprops=dict(facecolor='#212121', edgecolor='#212121', width=1, headwidth=4, headlength=4))

    ax.text(0.40, 0.085, "Yes", fontsize=7, fontweight='bold', color="#D32F2F")
    ax.text(0.60, 0.085, "No", fontsize=7, fontweight='bold', color="#388E3C")

    plt.title("UML Activity Diagram: End-to-End Decision & Workflow Process", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig("diagrams/uml_activity_diagram.png", dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    print("Generating 6 project architecture and UML diagrams...")
    draw_system_architecture()
    draw_dfd()
    draw_uml_class()
    draw_uml_sequence()
    draw_uml_state()
    draw_uml_activity()
    print("All 6 diagrams generated successfully in diagrams/!")

