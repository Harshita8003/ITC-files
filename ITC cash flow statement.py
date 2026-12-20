import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the Excel workbook
file_path = r"C:\Users\Vinay\Downloads\Python Files\python save files\ITC_Financial_Analysis\ITC_Financial_Data.xlsx"

cashflow = pd.read_excel(
    file_path,
    sheet_name="Cash Flow Statement"
)

cashflow.columns = (
    cashflow.columns
    .str.strip()
    .str.replace("–", "-", regex=False)
)

cashflow_metrics = [
    "Cash Generated from Operations",
    "Net Cash from Operating Activities"
]

operating_analysis = cashflow[
    cashflow["Particulars"].str.strip().isin(cashflow_metrics)
]

print("OPERATING CASH FLOW ANALYSIS")
print(operating_analysis.to_string(index=False))


#Calculate Operating Cash Flow Growth

operating_cash = operating_analysis.loc[
    operating_analysis["Particulars"] == "Net Cash from Operating Activities"
].iloc[0, 1:]

operating_cash = pd.to_numeric(operating_cash)

operating_cash_growth = operating_cash.pct_change() * 100

print("OPERATING CASH FLOW GROWTH (%)")
print(operating_cash_growth.round(2))


#Analyse Investing Activities
investing_metrics = [
    "Net Cash Used in Investing Activities"
]

investing_analysis = cashflow[
    cashflow["Particulars"].str.strip().isin(investing_metrics)
]

print("INVESTING CASH FLOW ANALYSIS")
print(investing_analysis.to_string(index=False))


#Analyse Financing Activities

financing_metrics = [
    "Net Cash Used in Financing Activities"
]

financing_analysis = cashflow[
    cashflow["Particulars"].str.strip().isin(financing_metrics)
]

print("FINANCING CASH FLOW ANALYSIS")
print(financing_analysis.to_string(index=False))

#Calculate Net Change in Cash
cash_change = cashflow.loc[
    cashflow["Particulars"].str.strip() == "Net Increase / (Decrease) in Cash and Cash Equivalents",
    ["FY 2023-24", "FY 2024-25", "FY 2025-26"]
].iloc[0]

print("NET INCREASE / DECREASE IN CASH (₹ Crore)")
print(cash_change)


#Calculate Operating Cash Flow Margin

revenue = pd.Series(
    [73891.43, 81612.78, 89913.33],
    index=["FY 2023-24", "FY 2024-25", "FY 2025-26"]
)

operating_cash_margin = (operating_cash / revenue) * 100

print("OPERATING CASH FLOW MARGIN (%)")
print(operating_cash_margin.round(2))






























