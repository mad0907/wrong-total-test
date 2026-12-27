"""Asks a local AI to add 30 numbers and write a report, then compares its total with the real one."""
import re

from langchain_ollama import ChatOllama
from openpyxl import Workbook

sales = [18450, 7325, 22980, 15640, 9875, 31260, 12745, 27890, 6430, 19985, 24310, 8765, 14590, 33125, 11840,
         26705, 5980, 17355, 21470, 10925, 29640, 13285, 8190, 25735, 16860, 7945, 30415, 12370, 23590, 18765]

book = Workbook()
sheet = book.active
sheet.title = "Sales"
sheet.append(["Day", "Sales"])
for day, amount in enumerate(sales, 1):
    sheet.append([day, amount])
book.save("sales.xlsx")

table = "\n".join(f"Day {day}: {amount}" for day, amount in enumerate(sales, 1))
model = ChatOllama(model="qwen3:4b-instruct", temperature=0)
report = model.invoke(f"{table}\n\nWrite a confident 3-line sales report. The first line must be: Total sales: <number>").content

print("AI REPORT:\n" + report)
found = re.search(r"total sales\D*([\d,]+)", report, re.I)
ai_total = int(found.group(1).replace(",", "")) if found else None
print("\nAI total:  ", ai_total)
print("Real total:", sum(sales))
print("Difference:", "AI gave no total" if ai_total is None else ai_total - sum(sales))
