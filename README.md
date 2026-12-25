# Titanic Exploratory Data Analysis (EDA)

A professional starter project for analysing the Titanic passenger dataset using Python, Pandas, NumPy, Matplotlib and Seaborn.

## Project structure

```text
Titanic-EDA/
├── data/                 # Dataset CSV (downloaded by the analysis script)
├── notebooks/            # Jupyter notebooks
├── outputs/
│   ├── figures/          # Generated charts
│   └── summary.txt       # Key statistical findings
├── report/               # Final PDF report (to be created in a later stage)
├── src/
│   └── analysis.py       # Reproducible EDA script
├── requirements.txt
└── .gitignore
```

## Setup in VS Code (Windows PowerShell)

1. Extract the ZIP file.
2. Open the extracted `Titanic-EDA` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/analysis.py
```

If PowerShell blocks environment activation, run this once in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

## Dataset

The script downloads the public Titanic CSV from the Data Science Dojo GitHub dataset repository into `data/titanic.csv` the first time it runs. An internet connection is required for this first download.

## Outputs

After running the script, check:

- `outputs/figures/` for charts
- `outputs/summary.txt` for summary statistics and findings

The final written report and notebook will be completed in later project stages.
