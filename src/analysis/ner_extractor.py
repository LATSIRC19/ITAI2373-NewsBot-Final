import spacy

class NERExtractor:
    def __init__(self, model_name="en_core_web_sm"):
        self.nlp = spacy.load(model_name)
    def extract_entities(self, text: str) -> list:
        return [{"text": e.text, "label": e.label_} for e in self.nlp(str(text or "")).ents]
