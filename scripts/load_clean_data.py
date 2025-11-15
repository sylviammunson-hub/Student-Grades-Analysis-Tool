import sys
from pathlib import Path
import pandas as pd


def main() -> None:
	# Build absolute paths relative to the repository layout so the script
	# works regardless of the current working directory.
	base = Path(__file__).resolve().parent.parent
	data_dir = base / "data"
	input_path = data_dir / "student_grades.csv"
	output_path = data_dir / "student_grades_cleaned.csv"

	try:
		print(f"Loading data from {input_path}")
		df = pd.read_csv(input_path)
	except pd.errors.EmptyDataError:
		print(f"Input file '{input_path}' is empty or has no columns. Please check the file contents.", file=sys.stderr)
		return
	except FileNotFoundError:
		print(f"Input file '{input_path}' not found. Expected at: {input_path}", file=sys.stderr)
		return
	except Exception as e:
		print(f"Error loading '{input_path}': {e}", file=sys.stderr)
		raise

	rows_before = len(df)
	# Clean data
	df.fillna(df.mean(numeric_only=True), inplace=True)
	df.drop_duplicates(inplace=True)
	rows_after = len(df)

	try:
		df.to_csv(output_path, index=False)
	except Exception as e:
		print(f"Error saving cleaned data to '{output_path}': {e}", file=sys.stderr)
		raise

	print(f"Rows before: {rows_before}, after: {rows_after}")
	print("✅ Data cleaned and saved!")


if __name__ == "__main__":
	main()
