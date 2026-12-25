"""
Titanic Exploratory Data Analysis
Run from the project root:
    python src/analysis.py
"""

from pathlib import Path
import urllib.request

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
FIGURES_DIR = ROOT / "outputs" / "figures"
DATA_PATH = DATA_DIR / "titanic.csv"
SUMMARY_PATH = ROOT / "outputs" / "summary.txt"

DATA_URL = (
    "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
)

DATA_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
(ROOT / "outputs").mkdir(parents=True, exist_ok=True)

def load_data() -> pd.DataFrame:
    """Load the Titanic CSV, downloading it if it is not present."""
    if not DATA_PATH.exists():
        print("Downloading Titanic dataset...")
        try:
            urllib.request.urlretrieve(DATA_URL, DATA_PATH)
        except Exception as exc:
            raise RuntimeError(
                "Dataset download failed. Check your internet connection "
                "or place titanic.csv inside the data folder."
            ) from exc

    df = pd.read_csv(DATA_PATH)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def save_charts(df: pd.DataFrame) -> None:
    """Create and save the main EDA visualizations."""
    sns.set_theme(style="whitegrid")

    # Overall survival
    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="Survived")
    plt.title("Titanic Passenger Survival Count")
    plt.xlabel("Survived (0 = No, 1 = Yes)")
    plt.ylabel("Number of passengers")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "survival_count.png", dpi=300)
    plt.close()

    # Survival by sex
    plt.figure(figsize=(7, 5))
    sns.barplot(data=df, x="Sex", y="Survived", errorbar=None)
    plt.title("Survival Rate by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Survival rate")
    plt.ylim(0, 1)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "survival_by_gender.png", dpi=300)
    plt.close()

    # Survival by passenger class
    plt.figure(figsize=(7, 5))
    sns.barplot(data=df, x="Pclass", y="Survived", errorbar=None)
    plt.title("Survival Rate by Passenger Class")
    plt.xlabel("Passenger class")
    plt.ylabel("Survival rate")
    plt.ylim(0, 1)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "survival_by_class.png", dpi=300)
    plt.close()

    # Age distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="Age", bins=30, kde=True)
    plt.title("Passenger Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of passengers")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "age_distribution.png", dpi=300)
    plt.close()

    # Fare distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="Fare", bins=30, kde=True)
    plt.title("Passenger Fare Distribution")
    plt.xlabel("Fare")
    plt.ylabel("Number of passengers")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fare_distribution.png", dpi=300)
    plt.close()

    # Correlation heatmap for numeric columns
    plt.figure(figsize=(9, 6))
    numeric_df = df.select_dtypes(include=np.number)
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "correlation_heatmap.png", dpi=300)
    plt.close()

def write_summary(df: pd.DataFrame) -> None:
    """Write key descriptive statistics and findings to a text file."""
    total = len(df)
    survived = int(df["Survived"].sum())
    survival_rate = df["Survived"].mean() * 100
    survival_by_sex = (df.groupby("Sex")["Survived"].mean() * 100).round(2)
    survival_by_class = (df.groupby("Pclass")["Survived"].mean() * 100).round(2)

    lines = [
        "TITANIC EXPLORATORY DATA ANALYSIS – SUMMARY",
        "=" * 48,
        f"Total passengers in dataset: {total}",
        f"Survived: {survived}",
        f"Did not survive: {total - survived}",
        f"Overall survival rate: {survival_rate:.2f}%",
        f"Average passenger age (excluding missing values): {df['Age'].mean():.2f}",
        f"Median passenger fare: {df['Fare'].median():.2f}",
        "",
        "Missing values by column:",
        df.isna().sum().to_string(),
        "",
        "Survival rate by gender (%):",
        survival_by_sex.to_string(),
        "",
        "Survival rate by passenger class (%):",
        survival_by_class.to_string(),
        "",
        "Dataset dimensions:",
        f"Rows: {df.shape[0]}",
        f"Columns: {df.shape[1]}",
        "",
        "Note: These are descriptive findings. Association does not by itself prove causation.",
    ]
    SUMMARY_PATH.write_text("\n".join(lines), encoding="utf-8")
    print("\n" + "\n".join(lines))

def main() -> None:
    df = load_data()

    print("\nFirst five rows:")
    print(df.head().to_string(index=False))

    print("\nDataset information:")
    df.info()

    print("\nDescriptive statistics:")
    print(df.describe(include="all").to_string())

    print("\nMissing values:")
    print(df.isna().sum().to_string())

    save_charts(df)
    write_summary(df)

    print(f"\nCharts saved to: {FIGURES_DIR}")
    print(f"Summary saved to: {SUMMARY_PATH}")
    print("\nEDA run completed successfully.")

if __name__ == "__main__":
    main()
