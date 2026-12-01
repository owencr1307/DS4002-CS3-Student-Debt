"""
Student Debt Case Study
Purpose: Explore historical federal student debt trends
and the contributions of recipient counts and average balances.

Required packages: pandas, matplotlib
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Locate and load the cleaned dataset
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "DATA" / "portfolio_clean.csv"
OUTPUT_DIR = ROOT / "OUTPUT"

OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE, parse_dates=["period_end"])
df = df.sort_values("period_end").reset_index(drop=True)

# 2. Explore the dataset
print("Dataset dimensions:", df.shape)
print("\nFirst five observations:")
print(df.head())

print("\nMissing values:")
print(df.isna().sum())

print("\nAnnual observations:", df["quarter"].isna().sum())
print("Quarterly observations:", df["quarter"].notna().sum())

# 3. Calculate average outstanding balance
# Billions of dollars / millions of recipients
# = thousands of dollars per recipient

df["total_avg_balance_thousands"] = (
    df["total_debt_billions"]
    / df["total_recipients_millions"]
)

# 4. Create visualizations

plots = [
    (
        "total_debt_billions",
        "Total Federal Student Loan Debt",
        "Outstanding Debt ($ Billions)",
        "total_debt.png"
    ),
    (
        "total_recipients_millions",
        "Federal Student Loan Recipients",
        "Recipients (Millions)",
        "total_recipients.png"
    ),
    (
        "total_avg_balance_thousands",
        "Average Outstanding Balance per Recipient",
        "Average Balance ($ Thousands)",
        "average_balance.png"
    )
]

for column, title, ylabel, filename in plots:
    plt.figure(figsize=(10, 6))
    plt.plot(df["period_end"], df[column])
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel(ylabel)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=300)
    plt.close()

# 5. Calculate changes over the full period

start = df.iloc[0]
end = df.iloc[-1]

variables = [
    "total_debt_billions",
    "total_recipients_millions",
    "total_avg_balance_thousands"
]

for variable in variables:
    initial = start[variable]
    final = end[variable]
    change = final - initial
    percent_change = (change / initial) * 100

    print(f"\n{variable}")
    print(f"Initial value: {initial:.2f}")
    print(f"Final value: {final:.2f}")
    print(f"Absolute change: {change:.2f}")
    print(f"Percentage change: {percent_change:.2f}%")

# 6. Decompose total debt growth
# Total debt = recipients * average balance
# The midpoint method separates the two contributions.

r0 = start["total_recipients_millions"]
r1 = end["total_recipients_millions"]

a0 = start["total_avg_balance_thousands"]
a1 = end["total_avg_balance_thousands"]

recipient_effect = (r1 - r0) * ((a0 + a1) / 2)
balance_effect = (a1 - a0) * ((r0 + r1) / 2)

total_change = (
    end["total_debt_billions"]
    - start["total_debt_billions"]
)

print("\nDebt Growth Decomposition")
print(f"Total debt change: ${total_change:.2f} billion")
print(f"Recipient-count effect: ${recipient_effect:.2f} billion")
print(f"Average-balance effect: ${balance_effect:.2f} billion")

print(f"Recipient contribution: {100 * recipient_effect / total_change:.2f}%")
print(f"Balance contribution: {100 * balance_effect / total_change:.2f}%")

# 7. Verify that the contributions reconcile

error = total_change - (recipient_effect + balance_effect)

print(f"Reconciliation error: {error:.8f}")

print("\nAnalysis complete.")
print("Figures saved to:", OUTPUT_DIR)

