class IntentClassifier:
    def classify(self, query: str) -> str:
        q = query.lower()
        if any(w in q for w in ["topic", "trend"]): return "topic_exploration"
        if any(w in q for w in ["translate", "spanish", "french"]): return "translation"
        return "news_search"
