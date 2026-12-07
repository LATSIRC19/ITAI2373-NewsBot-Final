from deep_translator import GoogleTranslator
class NewsTranslator:
    def translate(self, text: str, target="en") -> str:
        try:
            return GoogleTranslator(source="auto", target=target).translate(str(text)[:4500])
        except Exception:
            return str(text)
