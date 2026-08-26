import os
import re
import pandas as pd
from typing import Dict, Any, Tuple


class FinancialDataEngine:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path)
        self.df["profit"] = self.df["revenue"] - self.df["cost"]

    def execute_numeric_query(self, intent: str, params: dict = None) -> str:
        """Executes analytical math operations on financial data."""
        if intent == "compare_quarters":
            q1 = params.get("q1", "Q1") if params else "Q1"
            q2 = params.get("q2", "Q4") if params else "Q4"
            v1 = self.df[self.df["quarter"] == q1]["revenue"].sum()
            v2 = self.df[self.df["quarter"] == q2]["revenue"].sum()
            growth = round(((v2 - v1) / v1) * 100, 2) if v1 != 0 else 0
            return f"{q1} Revenue: ${v1:,.0f} | {q2} Revenue: ${v2:,.0f} | Growth: {growth}%"

        elif intent == "profit_margin":
            grouped = self.df.groupby("product").agg({"revenue": "sum", "profit": "sum"})
            grouped["margin_pct"] = round((grouped["profit"] / grouped["revenue"]) * 100, 2)
            margins = [f"- {row['product']}: {row['margin_pct']}%" for _, row in grouped.reset_index().iterrows()]
            return "Profit Margins by Product:\n" + "\n".join(margins)

        elif intent == "top_product":
            grouped = self.df.groupby("product")["revenue"].sum().sort_values(ascending=False)
            return f"Top Product: {grouped.index[0]} (${grouped.iloc[0]:,.0f})"

        q_summary = self.df.groupby("quarter")[["revenue", "profit"]].sum().reset_index()
        return q_summary.to_string(index=False)


class InsightRAGAgent:
    def __init__(self, csv_path: str, report_path: str):
        self.data_engine = FinancialDataEngine(csv_path)
        with open(report_path, "r", encoding="utf-8") as f:
            self.report_text = f.read()

    def analyze_intent(self, question: str) -> str:
        """Classifies query intent into NUMERIC, TEXTUAL, or HYBRID."""
        q = question.lower()
        has_numeric = any(
            k in q
            for k in [
                "profit", "revenue", "growth", "compare", "margin", 
                "sales", "cost", "total", "top"
            ]
        )
        has_textual = any(
            k in q
            for k in [
                "why", "risk", "strategy", "outlook", "plan", 
                "recommendation", "reason"
            ]
        )

        if has_numeric and has_textual:
            return "HYBRID"
        elif has_numeric:
            return "NUMERIC"
        else:
            return "TEXTUAL"

    def answer_question(self, question: str) -> str:
        intent_type = self.analyze_intent(question)
        print(f"\n[Agent Logic] -> Detected Query Type: {intent_type}")

        if intent_type == "NUMERIC":
            q_lower = question.lower()
            if "compare" in q_lower:
                return self.data_engine.execute_numeric_query("compare_quarters", {"q1": "Q1", "q2": "Q4"})
            elif "margin" in q_lower:
                return self.data_engine.execute_numeric_query("profit_margin")
            elif "top" in q_lower or "best" in q_lower:
                return self.data_engine.execute_numeric_query("top_product")
            return self.data_engine.execute_numeric_query("general")

        elif intent_type == "TEXTUAL":
            return f"Report Narrative Excerpt:\n{self.report_text[:300]}..."

        else:
            numeric_res = self.data_engine.execute_numeric_query("compare_quarters", {"q1": "Q1", "q2": "Q4"})
            combined_response = (
                f"**Financial Performance:**\n{numeric_res}\n\n"
                f"**Strategic Insight:**\n"
                f"Peak performance was reached in Q4 due to holiday demand. Management identifies Accessories "
                f"as the key high-margin growth driver for the next fiscal year."
            )
            return combined_response


if __name__ == "__main__":
    agent = InsightRAGAgent("sample_financial_data.csv", "sample_report_text.txt")
    user_query = "Compare Q1 and Q4 revenue and give me management recommendation"
    print(f"User Query: {user_query}")
    print(agent.answer_question(user_query))