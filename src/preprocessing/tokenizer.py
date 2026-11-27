import json
import os
import string
import re
from urllib.parse import unquote

class CharacterTokenizer:
    """
    Character-level tokenizer for URL strings.
    Converts raw URL text into sequences of character indices using a reproducible vocabulary.
    Special tokens:
      <PAD>: 0 (Padding token)
      <UNK>: 1 (Unknown character token)
    """
    def __init__(self, max_length=200):
        self.max_length = max_length
        self.pad_token = "<PAD>"
        self.unk_token = "<UNK>"
        self.pad_idx = 0
        self.unk_idx = 1
        
        # Build vocabulary from printable ASCII characters
        # Using sorted unique printable characters ensures determinism across systems
        printable_chars = sorted(list(set(string.printable) - {'\r', '\n', '\t', '\x0b', '\x0c'}))
        self.char2idx = {self.pad_token: self.pad_idx, self.unk_token: self.unk_idx}
        for i, char in enumerate(printable_chars):
            self.char2idx[char] = i + 2
            
        self.idx2char = {idx: char for char, idx in self.char2idx.items()}
        self.vocab_size = len(self.char2idx)

    def clean_url(self, url: str) -> str:
        """
        Clean and normalize raw URL string:
        - Strip whitespace
        - Decode URL encoded characters safely (%20 -> ' ', etc.)
        - Remove protocol prefix (http://, https://, ftp://) and www. to eliminate protocol bias
        - Remove control characters
        """
        if not isinstance(url, str):
            url = str(url) if url is not None else ""
        url = url.strip()
        try:
            url = unquote(url)
        except Exception:
            pass
        # Strip protocol and leading www to enforce true domain & sequence invariance
        url = re.sub(r'^(?:https?|ftp)://', '', url, flags=re.IGNORECASE)
        url = re.sub(r'^www\.', '', url, flags=re.IGNORECASE)
        # Replace non-printable ASCII or control characters
        url = re.sub(r'[\r\n\t\x00-\x1f\x7f-\x9f]', '', url)
        return url

    def encode(self, url: str) -> list:
        """
        Encode a single URL into a list of character indices with fixed length (truncation/padding).
        """
        cleaned = self.clean_url(url)
        indices = []
        for char in cleaned:
            indices.append(self.char2idx.get(char, self.unk_idx))
            
        # Truncation
        if len(indices) > self.max_length:
            indices = indices[:self.max_length]
        else:
            # Padding
            indices = indices + [self.pad_idx] * (self.max_length - len(indices))
            
        return indices

    def decode(self, indices: list) -> str:
        """
        Decode a list of indices back into URL text (excluding PAD).
        """
        chars = []
        for idx in indices:
            if idx == self.pad_idx:
                continue
            chars.append(self.idx2char.get(idx, '?'))
        return "".join(chars)

    def save(self, filepath: str):
        """Save tokenizer configuration and vocabulary mapping to JSON."""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        data = {
            "max_length": self.max_length,
            "vocab_size": self.vocab_size,
            "char2idx": self.char2idx
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, filepath: str):
        """Load tokenizer from JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        tokenizer = cls(max_length=data["max_length"])
        tokenizer.char2idx = data["char2idx"]
        tokenizer.idx2char = {int(v): k for k, v in tokenizer.char2idx.items()}
        tokenizer.vocab_size = data["vocab_size"]
        return tokenizer
