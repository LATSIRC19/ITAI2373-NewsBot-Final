from sklearn.decomposition import LatentDirichletAllocation, NMF
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

class TopicModeler:
    def __init__(self, n_topics=5, method="nmf"):
        self.n_topics = n_topics
        self.method = method
        self.vectorizer = TfidfVectorizer(max_df=0.9, min_df=2, stop_words="english") if method == "nmf" else CountVectorizer(max_df=0.9, min_df=2, stop_words="english")
        self.model = NMF(n_components=n_topics, random_state=42) if method == "nmf" else LatentDirichletAllocation(n_components=n_topics, random_state=42)

    def fit_transform(self, docs):
        return self.model.fit_transform(self.vectorizer.fit_transform(docs))
