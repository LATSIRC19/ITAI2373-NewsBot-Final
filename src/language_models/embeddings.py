from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SemanticSearchEngine:
    def __init__(self):
        self.tfidf = TfidfVectorizer(stop_words="english", max_features=5000)
        self.docs = []
        self.meta = []
        self.mat = None

    def index_documents(self, docs, meta=None):
        self.docs = list(docs)
        self.meta = meta or [{} for _ in self.docs]
        self.mat = self.tfidf.fit_transform(self.docs)

    def search(self, query: str, top_k: int = 3) -> list:
        sims = cosine_similarity(self.tfidf.transform([query]), self.mat)[0]
        return [{"score": round(float(sims[i]), 4), "text": self.docs[i][:180], "metadata": self.meta[i]} for i in sims.argsort()[::-1][:top_k]]
