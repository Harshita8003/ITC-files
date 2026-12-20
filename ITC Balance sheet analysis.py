import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the Excel workbook
file_path = r"C:\Users\Vinay\Downloads\Python Files\python save files\ITC_Financial_Analysis\ITC_Financial_Data.xlsx"

balance = pd.read_excel(
    file_path,
    sheet_name="Balance Sheet"
)

balance.columns = (
    balance.columns.str.strip().str.replace("–", "-", regex=False)
)

# Balance Sheet Analysis
balance_metrics = balance[
    balance["Particulars"].isin([
        "Total Assets",
        "Total Equity"
    ])
]

print(balance_metrics.to_string(index=False))

balance_metrics = balance[
    balance["Particulars"].str.strip().str.upper().isin([
        "TOTAL ASSETS",
        "TOTAL EQUITY"
    ])
]

print(balance_metrics.to_string(index=False))


#Asset Growth and Equity Growth
balance_growth = (
    balance_metrics
    .set_index("Particulars")
    .pct_change(axis=1) * 100
)

print("ASSET AND EQUITY GROWTH (%)")
print(balance_growth.round(2))


#Liabilities and Borrowings Analysis
liability_metrics = balance[
    balance["Particulars"].str.strip().str.upper().isin([
        "TOTAL NON-CURRENT LIABILITIES",
        "TOTAL CURRENT LIABILITIES",
        "NON-CURRENT BORROWINGS",
        "CURRENT BORROWINGS"
    ])
]

print("LIABILITIES AND BORROWINGS")
print(liability_metrics.to_string(index=False))

#Calculate Debt-to-Equity Ratio

total_borrowings = (
    balance.loc[
        balance["Particulars"].isin([
            "Non-current Borrowings",
            "Current Borrowings"
        ]),
        ["FY 2023-24", "FY 2024-25", "FY 2025-26"]
    ].sum()
)

total_equity = balance.loc[
    balance["Particulars"] == "Total Equity",
    ["FY 2023-24", "FY 2024-25", "FY 2025-26"]
].iloc[0]

debt_equity = total_borrowings / total_equity

print("TOTAL BORROWINGS")
print(total_borrowings)

print("\nDEBT-TO-EQUITY RATIO")
print(debt_equity.round(3))


#Calculate Current Ratio

current_assets = balance.loc[
    balance["Particulars"] == "Total Current Assets",
    ["FY 2023-24", "FY 2024-25", "FY 2025-26"]
].iloc[0]

current_liabilities = balance.loc[
    balance["Particulars"] == "Total Current Liabilities",
    ["FY 2023-24", "FY 2024-25", "FY 2025-26"]
].iloc[0]

current_ratio = current_assets / current_liabilities

print("CURRENT RATIO")
print(current_ratio.round(2))

#Calculate Working Capital

working_capital = current_assets - current_liabilities

print("WORKING CAPITAL (₹ Crore)")
print(working_capital.round(2))

























