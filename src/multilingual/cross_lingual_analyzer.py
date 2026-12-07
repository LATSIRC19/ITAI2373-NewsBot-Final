from src.multilingual.language_detector import LanguageDetector
from src.multilingual.translator import NewsTranslator
from src.analysis.sentiment_analyzer import SentimentAnalyzer

class CrossLingualAnalyzer:
    def __init__(self):
        self.det = LanguageDetector()
        self.tr = NewsTranslator()
        self.sent = SentimentAnalyzer()
    def analyze(self, text: str, target="en") -> dict:
        info = self.det.detect(text)
        en = text if info["language"] == target else self.tr.translate(text, target=target)
        return {"language": info["language"], "translated": en, "sentiment": self.sent.analyze(en)}
