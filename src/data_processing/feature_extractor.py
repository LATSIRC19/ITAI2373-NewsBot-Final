from sklearn.feature_extraction.text import TfidfVectorizer

class FeatureExtractor:
    def __init__(self, max_features=5000, ngram_range=(1, 2)):
        self.vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=ngram_range, min_df=2, max_df=0.85)
    def fit_transform(self, texts):
        return self.vectorizer.fit_transform(texts)
    def transform(self, texts):
        return self.vectorizer.transform(texts)
