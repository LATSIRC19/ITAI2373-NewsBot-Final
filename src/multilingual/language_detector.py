from langdetect import detect_langs
class LanguageDetector:
    def detect(self, text: str) -> dict:
        top = detect_langs(str(text))[0]
        return {"language": top.lang, "confidence": round(float(top.prob), 4)}
