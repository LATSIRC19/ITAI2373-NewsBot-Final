import re, nltk, pandas as pd
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    nltk.download(pkg, quiet=True)

class TextPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words("english"))
        self.lemmatizer = WordNetLemmatizer()

    def preprocess(self, text: str) -> str:
        if not isinstance(text, str):
            return ""
        text = re.sub(r"<[^>]+>|http\S+|www\S+|\S+@\S+", " ", text.lower())
        text = re.sub(r"[^a-z\s]", " ", text)
        tokens = [self.lemmatizer.lemmatize(w) for w in word_tokenize(text) if w not in self.stop_words and len(w) > 2]
        return " ".join(tokens)
