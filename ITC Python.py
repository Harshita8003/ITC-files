import pandas as pd

file_path = r"C:\Users\Vinay\Downloads\Python Files\python save files\ITC_Financial_Analysis\ITC_Financial_Data.xlsx"

income = pd.read_excel(file_path, sheet_name="Income Statement")
balance = pd.read_excel(file_path, sheet_name="Balance Sheet")
cashflow = pd.read_excel(file_path, sheet_name="Cash Flow Statement")

print("Income Statement:", income.shape)
print("Balance Sheet:", balance.shape)
print("Cash Flow Statement:", cashflow.shape)

print("INCOME STATEMENT COLUMNS")
print(income.columns.tolist())

print("\nBALANCE SHEET COLUMNS")
print(balance.columns.tolist())

print("\nCASH FLOW STATEMENT COLUMNS")
print(cashflow.columns.tolist())

income.columns = income.columns.str.strip().str.replace("–", "-", regex=False)
balance.columns = balance.columns.str.strip().str.replace("–", "-", regex=False)
cashflow.columns = cashflow.columns.str.strip().str.replace("–", "-", regex=False)

print("Income:", income.columns.tolist())
print("Balance:", balance.columns.tolist())
print("Cash Flow:", cashflow.columns.tolist())


print("INCOME STATEMENT")
print(income.info())
print("\nMissing values:")
print(income.isnull().sum())

print("\nBALANCE SHEET")
print(balance.info())
print("\nMissing values:")
print(balance.isnull().sum())

print("\nCASH FLOW STATEMENT")
print(cashflow.info())
print("\nMissing values:")
print(cashflow.isnull().sum())

print("BALANCE SHEET BLANK ROWS")
print(balance[balance.isnull().any(axis=1)])

print("\nCASH FLOW FY 2025-26 VALUES")
print(cashflow[["Particulars", "FY 2025-26"]].to_string(index=False))

print("\nCASH FLOW NON-NUMERIC VALUES")
print(cashflow[
    cashflow["FY 2025-26"].apply(
        lambda x: not pd.isna(x) and not isinstance(x, (int, float))
    )
])

import numpy as np

cashflow["FY 2025-26"] = pd.to_numeric(
    cashflow["FY 2025-26"].replace("-", np.nan),
    errors="coerce"
)

print(cashflow.info())
print("\nMissing values:")
print(cashflow.isnull().sum())


revenue = income.loc[
    income["Particulars"] == "Revenue from Operations"
]

print(revenue)

#Revenue Growth Analysis

revenue_values = revenue.iloc[0, 1:].astype(float)

revenue_growth = revenue_values.pct_change() * 100

revenue_analysis = pd.DataFrame({
    "Revenue": revenue_values,
    "Revenue Growth (%)": revenue_growth
})

print(revenue_analysis.round(2))


#Chart

import matplotlib.pyplot as plt

years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

revenue_amounts = revenue_values.values

plt.figure(figsize=(9, 5))

plt.plot(
    years,
    revenue_amounts,
    marker="o",
    linewidth=2
)

plt.title("ITC Limited - Revenue Trend")
plt.xlabel("Financial Year")
plt.ylabel("Revenue (₹ Crore)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

#Expense Growth Analysis

total_income = income.loc[
    income["Particulars"] == "Total Income"
]

total_expenses = income.loc[
    income["Particulars"] == "Total Expenses"
]

print("TOTAL INCOME")
print(total_income)

print("\nTOTAL EXPENSES")
print(total_expenses)

#Calculate expense growth

expense_values = total_expenses.iloc[0, 1:].astype(float)

expense_growth = expense_values.pct_change() * 100

expense_analysis = pd.DataFrame({
    "Total Expenses": expense_values,
    "Expense Growth (%)": expense_growth
})

print(expense_analysis.round(2))


#Calculate Profit Growth
profit_rows = income[
    income["Particulars"].isin([
        "Profit Before Tax (Continuing Operations)",
        "Profit from Continuing Operations",
        "Total Profit for the Year"
    ])
]

print(profit_rows.to_string(index=False))


profit_metrics = [
    "Profit Before Tax (Continuing Operations)",
    "Profit from Continuing Operations"
]

profit_analysis = income[
    income["Particulars"].isin(profit_metrics)
].set_index("Particulars")

'''profit_growth = profit_analysis.iloc[:, 1:].pct_change(axis=1) * 100

print("PROFIT GROWTH (%)")
print(profit_growth.round(2))'''

profit_growth = profit_analysis.pct_change(axis=1) * 100

print("PROFIT GROWTH (%)")
print(profit_growth.round(2))


#Calculate Profit Margins
revenue_values = revenue.iloc[0, 1:].astype(float)

pbt_values = profit_analysis.loc[
    "Profit Before Tax (Continuing Operations)"
].astype(float)

net_profit_values = profit_analysis.loc[
    "Profit from Continuing Operations"
].astype(float)

margin_analysis = pd.DataFrame({
    "PBT Margin (%)": (pbt_values / revenue_values) * 100,
    "Net Profit Margin (%)": (net_profit_values / revenue_values) * 100
})

print(margin_analysis.round(2))

#Visualise Profit Margins

margin_analysis.plot(
    kind="line",
    marker="o",
    figsize=(9, 5),
    linewidth=2
)

plt.title("ITC Limited - Profit Margin Trend")
plt.xlabel("Financial Year")
plt.ylabel("Margin (%)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("Profit_Margin_Trend.png", dpi=300)
plt.show()



#Balance Sheet Analysis
balance_metrics = balance[
    balance["Particulars"].isin([
        "Total Assets",
        "Total Equity"
    ])
]

print(balance_metrics.to_string(index=False))



















