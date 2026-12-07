import numpy as np, nltk
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

class ArticleSummarizer:
    def summarize(self, text: str, num_sentences: int = 3) -> str:
        sents = sent_tokenize(str(text or ""))
        if len(sents) <= num_sentences:
            return " ".join(sents)
        scores = np.asarray(TfidfVectorizer(stop_words="english").fit_transform(sents).sum(axis=1)).ravel()
        return " ".join(sents[i] for i in sorted(scores.argsort()[-num_sentences:]))
