from dynamic_csv_engine import DynamicCSVEngine
from dynamic_rag_engine import DynamicRAGEngine


class DynamicInsightAgent:
    def __init__(self, csv_filepath: str = None, text_content: str = None):
        self.csv_engine = DynamicCSVEngine(csv_filepath) if csv_filepath else None
        self.rag_engine = DynamicRAGEngine(text_content) if text_content else None

    def analyze_intent(self, question: str) -> str:
        q = question.lower()
        has_numeric = any(
            k in q
            for k in [
                "revenue", "profit", "growth", "compare", "margin",
                "sales", "cost", "total", "top", "numbers", "statistics"
            ]
        )
        has_textual = any(
            k in q
            for k in [
                "why", "risk", "strategy", "outlook", "plan",
                "recommendation", "reason", "note", "future"
            ]
        )

        if has_numeric and has_textual:
            return "HYBRID"
        elif has_numeric:
            return "NUMERIC"
        else:
            return "TEXTUAL"

    def answer(self, question: str) -> str:
        intent = self.analyze_intent(question)
        response = f"[Agent Intent: {intent}]\n" + "=" * 40 + "\n"

        if intent == "NUMERIC" and self.csv_engine:
            response += "Numerical Data Summary:\n"
            response += self.csv_engine.get_statistical_summary()

        elif intent == "TEXTUAL" and self.rag_engine:
            results = self.rag_engine.search(question)
            response += "Relevant Narrative Context:\n"
            response += "\n---\n".join(results) if results else "No relevant context found."

        elif intent == "HYBRID":
            response += "1. Numerical Analysis:\n"
            if self.csv_engine:
                response += self.csv_engine.get_statistical_summary() + "\n\n"
            
            response += "2. Strategic Narrative Context:\n"
            if self.rag_engine:
                results = self.rag_engine.search(question)
                response += "\n---\n".join(results) if results else "No relevant context found."

        else:
            response += "Unable to process query with the uploaded files."

        return response


if __name__ == "__main__":
    import os

    csv_file = "sample_financial_data.csv"
    text_file = "sample_report_text.txt"

    text_data = ""
    if os.path.exists(text_file):
        with open(text_file, "r", encoding="utf-8") as f:
            text_data = f.read()

    agent = DynamicInsightAgent(
        csv_filepath=csv_file if os.path.exists(csv_file) else None,
        text_content=text_data if text_data else None
    )

    query = "Compare sales growth and give me the strategic outlook notes"
    print(agent.answer(query))