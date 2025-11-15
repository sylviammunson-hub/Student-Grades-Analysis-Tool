import sys
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt


def find_column(cols, keywords):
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

	input_path = data_dir / "student_grades_cleaned.csv"
	if not input_path.exists():
		input_path = data_dir / "student_grades.csv"

	if not input_path.exists():
		print(f"No input CSV found at {data_dir}.", file=sys.stderr)
		return

	print(f"Loading data from {input_path}")
	df = pd.read_csv(input_path)

	# Find sensible column names for features/target
	math_col = find_column(df.columns, ["math", "math_grade", "math_score"]) 
	attendance_col = find_column(df.columns, ["attendance", "attendance_percentage", "attend"]) 
	homework_col = find_column(df.columns, ["homework", "homework_completion", "hw"]) 

	# Choose predictors: prefer attendance and homework; fall back to attendance+another numeric column
	predictors = []
	if attendance_col:
		predictors.append(attendance_col)
	if homework_col:
		predictors.append(homework_col)

	if not predictors:
		# pick another numeric column besides the target if homework not available
		num_cols = list(df.select_dtypes(include=["number"]).columns)
		# remove math_col if present
		num_cols = [c for c in num_cols if c != math_col]
		if len(num_cols) >= 1:
			predictors.append(num_cols[0])

	if not math_col:
		print("Could not find a math grade column (e.g., 'Math_Grade' or 'math_score').", file=sys.stderr)
		return

	if not predictors:
		print("Could not find suitable predictor columns (attendance/homework/other numeric).", file=sys.stderr)
		return

	X = df[predictors]
	y = df[math_col]

	print(f"Using predictors: {predictors}, target: {math_col}")

	model = LinearRegression()
	model.fit(X, y)
	predictions = model.predict(X)

	r2 = r2_score(y, predictions)
	mse = mean_squared_error(y, predictions)
	rmse = mse ** 0.5
	print(f"R²: {r2:.3f}, RMSE: {rmse:.2f}")

	plt.figure()
	plt.scatter(y, predictions)
	plt.xlabel("Actual Grades")
	plt.ylabel("Predicted Grades")
	plt.title("Predicted vs Actual Math Grades")
	out_plot = outputs / "predicted_vs_actual.png"
	plt.savefig(out_plot)
	print(f"Saved plot to {out_plot}")
	print("✅ Model trained and prediction plot saved!")


if __name__ == "__main__":
	main()
