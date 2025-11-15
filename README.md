🎓 Student Grades Analysis Tool

### Objective
Analyze relationships between student grades, attendance, and other factors. Visualize trends and optionally predict performance.

### Features
- Data cleaning and validation
- Correlation and trend analysis
- Visualizations (heatmaps, scatter plots, boxplots)
- Optional linear regression model

### Tools Used
Python • Pandas • Matplotlib • Seaborn • scikit-learn • VS Code • GitHub

---

### How to Run
1. Create and activate a virtual environment (recommended):

```powershell
# Windows PowerShell (from project root)
python -m venv venv
.\venv\Scripts\Activate.ps1  # or use the cmd activate.bat
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run scripts in order:

```powershell
python scripts/load_clean_data.py
python scripts/eda_visualization.py
python scripts/linear_regression.py
```

4. View outputs in the `outputs/` folder (plots and cleaned CSV).

### Folder Structure

Student-Grades-Analysis-Tool/
 ├── data/
 ├── notebooks/
 ├── scripts/
 ├── outputs/
 └── README.md

---

## 🌐 Push to GitHub (recommended steps)

1. Create a repository on GitHub named `Student-Grades-Analysis-Tool`. Do NOT initialize with a README (you already have one).

2. In your project root (VS Code terminal), run:

```bash
git init
git add .
git commit -m "Initial commit: added data and analysis scripts"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Student-Grades-Analysis-Tool.git
git push -u origin main
```

Notes:
- Replace `YOUR_USERNAME` with your GitHub username.
- If prompted for credentials, use your GitHub username and a personal access token (PAT) for HTTPS, or configure SSH keys and use the SSH remote URL instead.

If you'd like, I can create a suggested `.gitignore` and help craft a minimal `requirements.txt` from the environment.

---

If you want me to run the git commands from this environment I can attempt it, but I can't complete the push without your GitHub credentials or a configured deploy key on this machine.

