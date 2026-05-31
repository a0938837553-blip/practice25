import numpy as np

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

print("=== 每個商品總庫存價值 ===")
for product, value in zip(product_names, inventory_value):
    print(f"{str(product)}: {value:.2f}")


best_index = np.argmax(sales_volume)

print("\n=== 最暢銷商品 ===")
print("商品名稱：", str(product_names[best_index]))
print("銷售量：", int(sales_volume[best_index]))

revenue = sales_volume * unit_price
total_revenue = np.sum(revenue)
discount_revenue = total_revenue * 0.9

print("\n=== 收入分析 ===")
print(f"原始收入：{total_revenue:.2f}")
print(f"9折後收入：{discount_revenue:.2f}")