import sys
from pathlib import Path

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def find_column(cols, keywords):
	"""Return first column name that contains any of the keywords (case-insensitive)."""
	low = [c.lower() for c in cols]
	for kw in keywords:
		for i, name in enumerate(low):
			if kw in name:
				return cols[i]
	return None


def main() -> None:
	base = Path(__file__).resolve().parent.parent
	data_dir = base / "data"
	outputs = base / "outputs"
	outputs.mkdir(parents=True, exist_ok=True)

	# Prefer cleaned data if available, fall back to raw CSV
	input_path = data_dir / "student_grades_cleaned.csv"
	if not input_path.exists():
		input_path = data_dir / "student_grades.csv"

	if not input_path.exists():
		print(f"No input CSV found at {data_dir}. Expected 'student_grades_cleaned.csv' or 'student_grades.csv'.", file=sys.stderr)
		return

	print(f"Loading data from {input_path}")
	df = pd.read_csv(input_path)

	# Use only numeric columns for correlation to avoid conversion errors
	numeric_df = df.select_dtypes(include=["number"]) 
	print(f"Numeric columns used for correlation: {list(numeric_df.columns)}")

	if numeric_df.shape[1] >= 2:
		plt.figure(figsize=(8, 6))
		sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
		plt.title("Correlation Heatmap")
		plt.tight_layout()
		out_heat = outputs / "correlation_heatmap.png"
		plt.savefig(out_heat)
		print(f"Saved heatmap to {out_heat}")
	else:
		print("Not enough numeric columns to compute correlation. Skipping heatmap.")

	# Attendance vs Grades scatter — try to find reasonable column names
	attendance_col = find_column(df.columns, ["attendance", "attend"]) 
	math_col = find_column(df.columns, ["math", "math_grade", "math_score"])

	if attendance_col and math_col:
		plt.figure(figsize=(6, 4))
		sns.scatterplot(x=attendance_col, y=math_col, data=df)
		plt.title("Attendance vs Math Grade")
		plt.tight_layout()
		out_scatter = outputs / "attendance_vs_grades.png"
		plt.savefig(out_scatter)
		print(f"Saved scatter plot to {out_scatter}")
	else:
		print(f"Could not find suitable columns for attendance vs math scatter. Found attendance: {attendance_col}, math: {math_col}")

	print("✅ Visualizations saved in outputs folder (where applicable)!")


if __name__ == "__main__":
	main()
