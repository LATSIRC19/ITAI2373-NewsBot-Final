import sys
sys.path.insert(0, ".")
from src.data_processing.text_preprocessor import TextPreprocessor
from src.analysis.sentiment_analyzer import SentimentAnalyzer
from src.language_models.embeddings import SemanticSearchEngine
from src.conversation.query_processor import QueryProcessor

def test_pipeline():
    tp = TextPreprocessor()
    assert "apple" in tp.preprocess("Apple announced AI growth!")
    assert SentimentAnalyzer().analyze("Great victory and record profits!")["label"] == "positive"
    se = SemanticSearchEngine()
    se.index_documents(["AI software release", "Championship football win"], [{"category": "tech"}, {"category": "sport"}])
    assert "TECH" in QueryProcessor(se).process("AI software")
