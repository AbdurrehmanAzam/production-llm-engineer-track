import csv
from pathlib import Path

from matplotlib import pyplot as plt

CSV_FILE = Path(__file__).resolve().parent / "data" / "company_sales_data.csv"

plt.style.use("ggplot")
months = []
profit = []

with open(CSV_FILE) as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for row in csv_reader:
        months.append(int(row["month_number"]))
        profit.append(int(row["total_profit"]))

months.reverse()
profit.reverse()

plt.barh(months, profit, color="#0320FD")

plt.title("Company profit per month")

plt.xlabel("Total profit")
plt.ylabel("Month number")
plt.grid(True)
plt.show()
