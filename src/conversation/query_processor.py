from src.conversation.intent_classifier import IntentClassifier
from src.conversation.response_generator import ResponseGenerator

class QueryProcessor:
    def __init__(self, engine):
        self.engine = engine
        self.ic = IntentClassifier()
        self.rg = ResponseGenerator()
    def process(self, query: str) -> str:
        return self.rg.format_results(query, self.engine.search(query))
