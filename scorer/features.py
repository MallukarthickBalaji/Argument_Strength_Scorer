import spacy
from spacy.cli import download
from sentence_transformers import SentenceTransformer
from transformers import pipeline
import torch
from textblob import TextBlob
import os

# Device configuration
device = "cuda" if torch.cuda.is_available() else "cpu"

class FeatureExtractor:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FeatureExtractor, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        print("Loading spaCy model...")
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading 'en_core_web_sm'...")
            download("en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")
            
        print("Loading Sentence Transformer model...")
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2', device=device)
        
        print("Loading Zero-Shot Classification model (this might take a minute)...")
        # For fallacy detection
        self.zero_shot = pipeline(
            "zero-shot-classification", 
            model="facebook/bart-large-mnli",
            device=0 if device == "cuda" else -1
        )
        print("Models loaded successfully.")

    def parse_text(self, text):
        """Returns spaCy doc"""
        return self.nlp(text)

    def extract_sentences(self, doc):
        """Extracts list of sentences as strings"""
        return [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 3]

    def encode_sentences(self, sentences):
        """Vectorizes a list of strings into embeddings using SentenceTransformers"""
        if not sentences:
            return []
        return self.encoder.encode(sentences)
        
    def encode_text(self, text):
        """Vectorizes a single block of text"""
        return self.encoder.encode([text])[0]

    def get_sentiment(self, text):
        """Returns (polarity, subjectivity) using TextBlob"""
        blob = TextBlob(text)
        return blob.sentiment.polarity, blob.sentiment.subjectivity
        
feature_extractor = None

def get_extractor():
    global feature_extractor
    if feature_extractor is None:
        feature_extractor = FeatureExtractor()
    return feature_extractor
