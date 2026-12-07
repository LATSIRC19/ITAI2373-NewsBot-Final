import nltk
from nltk.corpus import wordnet
nltk.download("wordnet", quiet=True)

class ContentGenerator:
    def expand_query(self, query: str) -> str:
        words = query.split()
        for w in query.split():
            for syn in wordnet.synsets(w)[:1]:
                for l in syn.lemmas()[:2]:
                    t = l.name().replace("_", " ").lower()
                    if t not in words:
                        words.append(t)
        return " ".join(words)
