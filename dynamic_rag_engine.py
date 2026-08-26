import os
import re


class DynamicRAGEngine:
    def __init__(self, text_content: str = None, chunk_size: int = 300):
        self.chunk_size = chunk_size
        self.chunks = []
        if text_content:
            self.load_text(text_content)

    def load_text(self, text_content: str):
        paragraphs = [p.strip() for p in text_content.split("\n\n") if p.strip()]
        self.chunks = []

        for p in paragraphs:
            if len(p) <= self.chunk_size:
                self.chunks.append(p)
            else:
                words = p.split()
                current_chunk = []
                current_length = 0
                for word in words:
                    current_chunk.append(word)
                    current_length += len(word) + 1
                    if current_length >= self.chunk_size:
                        self.chunks.append(" ".join(current_chunk))
                        current_chunk = []
                        current_length = 0
                if current_chunk:
                    self.chunks.append(" ".join(current_chunk))

    def search(self, query: str, top_k: int = 2) -> list:
        if not self.chunks:
            return []

        query_words = set(w.lower() for w in re.findall(r"\w+", query) if len(w) > 2)
        scored_chunks = []

        for chunk in self.chunks:
            chunk_words = set(w.lower() for w in re.findall(r"\w+", chunk))
            score = len(query_words & chunk_words)
            if score > 0:
                scored_chunks.append((score, chunk))

        scored_chunks.sort(key=lambda x: x[0], reverse=True)
        return [chunk for score, chunk in scored_chunks[:top_k]]


if __name__ == "__main__":
    test_report = "sample_report_text.txt"
    if os.path.exists(test_report):
        with open(test_report, "r", encoding="utf-8") as f:
            text = f.read()

        rag_engine = DynamicRAGEngine(text)
        print("=== DYNAMIC RAG ENGINE TEST ===")
        print(f"Total Text Chunks Created: {len(rag_engine.chunks)}\n")

        query = "What is the strategic note about Accessories?"
        results = rag_engine.search(query)

        print(f"Query: {query}")
        print("Search Results:")
        for idx, res in enumerate(results, 1):
            print(f"[{idx}] {res}\n")