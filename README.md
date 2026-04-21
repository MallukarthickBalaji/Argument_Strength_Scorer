# Argument Strength Scorer

An end-to-end NLP application built with Python, spaCy, Hugging Face Transformers, and Gradio to evaluate the strength of an argument across multiple dimensions.

## Features
- Overall strength score (0-100%).
- Detailed breakdowns for Structural Logic, Evidence, Coherence, Relevance, Persuasiveness, and Fallacy Avoidance.
- Zero-Shot classification for detecting logical fallacies (e.g. ad hominem).
- Suggestions for improving weak arguments.
- Side-by-side comparison of two arguments.

## Setup Instructions

1. **Ensure you have Python 3.9+** installed.
2. **Open a terminal (Command Prompt or PowerShell) and navigate to this folder:**
   ```bash
   cd "C:\Users\Karthick Balaji\Desktop\Argument_Strength_Scorer"
   ```
3. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```
4. *Optional but recommended*: The app will attempt to automatically download the spaCy model on first run. If you run into permission issues, you can run this manually:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Running the App

1. **Run the Gradio UI**
   ```bash
   python app.py
   ```
2. **Access the Web Interface**
   Open your browser and navigate to the local URL provided in the terminal (usually `http://127.0.0.1:7860`).

> The first run might take a couple of minutes slightly longer as the application securely downloads the required open-source Hugging Face Models (`all-MiniLM-L6-v2` and `facebook/bart-large-mnli`) into your system's cache folder.
