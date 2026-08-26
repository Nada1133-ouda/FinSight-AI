import pandas as pd


class DynamicCSVEngine:
    def __init__(self, csv_filepath: str):
        self.filepath = csv_filepath
        # Read the CSV dynamically without assuming any column names
        self.df = pd.read_csv(csv_filepath)

    def get_schema_summary(self) -> dict:
        """Dynamically inspects the dataset structure and data types."""
        return {
            "total_rows": len(self.df),
            "total_columns": len(self.df.columns),
            "columns": list(self.df.columns),
            "data_types": {col: str(dtype) for col, dtype in self.df.dtypes.items()},
            "numeric_columns": list(self.df.select_dtypes(include=["number"]).columns),
            "text_columns": list(self.df.select_dtypes(include=["object"]).columns),
        }

    def get_sample_data(self, rows: int = 3) -> str:
        """Returns a string representation of the first few rows."""
        return self.df.head(rows).to_string(index=False)

    def get_statistical_summary(self) -> str:
        """Dynamically computes summary statistics for numeric columns."""
        numeric_cols = self.df.select_dtypes(include=["number"])
        if numeric_cols.empty:
            return "No numeric columns found for statistical analysis."
        return numeric_cols.describe().to_string()


# ==========================================
# Test Execution with ANY CSV file
# ==========================================
if __name__ == "__main__":
    # You can pass sample_financial_data.csv OR any other CSV file path here!
    test_file = "sample_financial_data.csv"

    engine = DynamicCSVEngine(test_file)
    schema = engine.get_schema_summary()

    print("=== DYNAMIC SCHEMA DETECTION ===")
    print(f"File: {test_file}")
    print(f"Total Rows: {schema['total_rows']}")
    print(f"Total Columns: {schema['total_columns']}")
    print(f"Numeric Columns Found: {schema['numeric_columns']}")
    print(f"Text Columns Found: {schema['text_columns']}\n")

    print("=== DATA SAMPLE ===")
    print(engine.get_sample_data())

    print("\n=== DYNAMIC STATISTICAL SUMMARY ===")
    print(engine.get_statistical_summary())