import numpy as np

# 讀取 CSV
data = np.genfromtxt(
    "Grocery_Inventory_and_Sales_Dataset.csv",
    delimiter=",",
    names=True,
    dtype=None,
    encoding="utf-8"
)

product_names = data["Product_Name"]
stock_quantity = np.char.strip(data["Stock_Quantity"].astype(str)).astype(float)

unit_price_str = data["Unit_Price"].astype(str)
unit_price_clean = np.char.replace(unit_price_str, "$", "")
unit_price = np.char.strip(unit_price_clean).astype(float)

sales_volume = np.char.strip(data["Sales_Volume"].astype(str)).astype(float)

inventory_value = stock_quantity * unit_price

best_index = np.argmax(sales_volume)

revenue = sales_volume * unit_price
total_revenue = np.sum(revenue)
discount_revenue = total_revenue * 0.9

with open("analysis_report.txt", "w", encoding="utf-8") as f:
    f.write("(1).計算每個商品的總庫存價值\n")
    for product, value in zip(product_names, inventory_value):
        f.write(f"{str(product)}: {value:.2f}\n")

    f.write(f"\n(2).找出最暢銷\n")
    f.write(f"商品名稱：{str(product_names[best_index])}\n")
    f.write(f"銷售量：{int(sales_volume[best_index])}\n")

    f.write(f"\n(3).計算9折後的收入\n")
    f.write(f"原始收入：{total_revenue:.2f}\n")
    f.write(f"9折後收入：{discount_revenue:.2f}\n")