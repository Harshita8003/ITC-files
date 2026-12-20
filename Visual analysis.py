#Revenue vs Net Profit Trend
import matplotlib.pyplot as plt

years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

revenue = [73891.43, 81612.78, 89913.33]

net_profit = [20190.82, 20036.47, 21018.15]

plt.figure(figsize=(10, 6))

plt.plot(years, revenue, marker="o", label="Revenue")
plt.plot(years, net_profit, marker="o", label="Net Profit")

plt.title("ITC - Revenue vs Net Profit Trend")
plt.xlabel("Financial Year")
plt.ylabel("Amount (₹ Crore)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("Revenue_vs_Net_Profit.png", dpi=300)
plt.show()


#Expense vs Revenue Growth
years = ["FY 2024-25", "FY 2025-26"]

revenue_growth_values = [10.45, 10.17]
expense_growth_values = [14.20, 12.32]

plt.figure(figsize=(9, 5))

plt.plot(
    years,
    revenue_growth_values,
    marker="o",
    label="Revenue Growth"
)

plt.plot(
    years,
    expense_growth_values,
    marker="o",
    label="Expense Growth"
)

plt.title("ITC - Revenue vs Expense Growth")
plt.xlabel("Financial Year")
plt.ylabel("Growth (%)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("Revenue_vs_Expense_Growth.png", dpi=300)
plt.show()


#Profitability Margin Trend
years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

pbt_margin = [35.73, 32.99, 31.18]

net_profit_margin = [27.32, 24.55, 23.38]

plt.figure(figsize=(9, 5))

plt.plot(years, pbt_margin, marker="o", label="PBT Margin")

plt.plot(years, net_profit_margin, marker="o", label="Net Profit Margin")

plt.title("ITC - Profitability Margin Trend")
plt.xlabel("Financial Year")
plt.ylabel("Margin (%)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("Profitability_Margin_Trend.png", dpi=300)
plt.show()

#Total Assets vs Total Equity

years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

total_assets = [91826.16, 88090.68, 93792.38]

total_equity = [74889.97, 70397.94, 72873.02]

plt.figure(figsize=(9, 5))

plt.plot(years, total_assets, marker="o", label="Total Assets")

plt.plot(years, total_equity, marker="o", label="Total Equity")

plt.title("ITC - Total Assets vs Total Equity")
plt.xlabel("Financial Year")
plt.ylabel("Amount (₹ Crore)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("Assets_vs_Equity.png", dpi=300)
plt.show()

#Borrowings Trend
years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

total_borrowings = [11.28, 91.26, 2186.22]

plt.figure(figsize=(9, 5))

plt.bar(years, total_borrowings)

plt.title("ITC - Total Borrowings Trend")
plt.xlabel("Financial Year")
plt.ylabel("Borrowings (₹ Crore)")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("Total_Borrowings_Trend.png", dpi=300)
plt.show()

#Operating Cash Flow Trend
years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

cash_generated = [23298.42, 23977.24, 24837.92]

operating_cash = [17178.86, 17627.04, 18464.31]

plt.figure(figsize=(9, 5))

plt.plot(years, cash_generated, marker="o",
         label="Cash Generated from Operations")

plt.plot(years, operating_cash, marker="o",
         label="Net Cash from Operating Activities")

plt.title("ITC - Operating Cash Flow Trend")
plt.xlabel("Financial Year")
plt.ylabel("Amount (₹ Crore)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("Operating_Cash_Flow_Trend.png", dpi=300)
plt.show()

#Cash Flow Activities Comparison
import numpy as np

years = ["FY 2023-24", "FY 2024-25", "FY 2025-26"]

operating = [17178.86, 17627.04, 18464.31]

investing = [1562.77, -364.10, -2320.74]

financing = [-18550.96, -17037.40, -16147.12]

x = np.arange(len(years))
width = 0.25

plt.figure(figsize=(10, 6))

plt.bar(x - width, operating, width, label="Operating Activities")
plt.bar(x, investing, width, label="Investing Activities")
plt.bar(x + width, financing, width, label="Financing Activities")

plt.axhline(0, linewidth=0.8)

plt.title("ITC - Cash Flow Activities Comparison")
plt.xlabel("Financial Year")
plt.ylabel("Cash Flow (₹ Crore)")

plt.xticks(x, years)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("Cash_Flow_Activities_Comparison.png", dpi=300)
plt.show()




























































































