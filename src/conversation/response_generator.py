class ResponseGenerator:
    def format_results(self, query: str, results: list) -> str:
        return "\n".join([f"Results for '{query}':"] + [f"- [{r['metadata'].get('category','news').upper()}] {r['text']}" for r in results])
