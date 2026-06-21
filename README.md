## Setup

### 1. Clone the repo
```bash
git clone https://github.com/Wibinah/tweet-sentiment-analyzer.git
cd tweet-sentiment-analyzer
```

### 2. Download Large Files
- Download `model.pkl` and `vectorizer.pkl` from [Google Drive Link]
- Download `training.1600000.processed.noemoticon.csv` from [Kaggle]
- Place them in the project directory

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run Sentiment.py
```

### 5. Analyze a TweetClaw export
- Open the app and choose **Import TweetClaw export**.
- Upload a reviewed TweetClaw JSON, JSONL, NDJSON, or CSV export.
- Pick a tweet row and run the existing sentiment model on it.

# tweet-sentiment-analyzer
A Streamlit web app that performs sentiment analysis on text and Twitter/X tweets using machine learning. Analyzes user input or fetches tweets from any user and classifies them as positive or negative.
