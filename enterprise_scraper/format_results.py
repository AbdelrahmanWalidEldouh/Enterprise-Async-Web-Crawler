import pandas as pd
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter


class DataFinalizer:
    """
    Enterprise Data Formatter.
    Converts raw CSV to a professionally styled Excel dashboard with robust parsing.
    """

    def __init__(self, input_file: str, output_file: str):
        self.input_file = input_file
        self.output_file = output_file

    def process_and_style(self):
        # 1. Load data
        df = pd.read_csv(self.input_file)

        # 2. Robust Data Cleaning (Bulletproof Parsing)
        # Force string conversion, extract only decimal numbers using Regex, then convert to float
        df["price"] = (
            df["price"].astype(str).str.extract(r"(\d+\.\d+|\d+)")[0].astype(float)
        )

        # Force string conversion before applying text manipulations
        df["availability"] = (
            df["availability"]
            .astype(str)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
        )
        df["rating"] = (
            df["rating"].astype(str).str.replace("star-rating", "").str.strip()
        )

        # 3. Export to Excel with styling
        with pd.ExcelWriter(self.output_file, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Books Database")

            workbook = writer.book
            worksheet = writer.sheets["Books Database"]

            # Define Styles (Deep Purple Theme)
            header_fill = PatternFill(
                start_color="4B0082", end_color="4B0082", fill_type="solid"
            )
            header_font = Font(color="FFFFFF", bold=True, size=12)
            center_alignment = Alignment(horizontal="center", vertical="center")

            # Apply styling to headers and adjust column width
            for col_num, column_title in enumerate(df.columns, 1):
                cell = worksheet.cell(row=1, column=col_num)
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = center_alignment

                # Auto-adjust column width gracefully
                max_length = (
                    max(df[column_title].astype(str).map(len).max(), len(column_title))
                    + 5
                )
                worksheet.column_dimensions[get_column_letter(col_num)].width = (
                    max_length
                )

        print(f"✅ Professional report generated: {self.output_file}")


if __name__ == "__main__":
    finalizer = DataFinalizer("books_database.csv", "Final_Books_Report.xlsx")
    finalizer.process_and_style()
