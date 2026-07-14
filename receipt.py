#store receipt variables
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate_text = 0.075   # 7.5% sales tax

#converted to types for calculations
price1 =float(item1_price)
qty1 = int(item1_qty)
price2 = float(item2_price)
qty2 = int(item2_qty)
price3 = float(item3_price)
qty3 = int(item3_qty)
tax_rate = float(tax_rate_text)

#the math for items
item1_total = price1 * qty1
item2_total = price2 * qty2
item3_total = price3 * qty3

subtotal = item1_total + item2_total + item3_total
tax = subtotal * tax_rate
total = subtotal + tax

#Display results
print("=" * 40)
print(f"STORE RECEIPT")
print("=" * 40)
print(f"{item1_name}    ${price1} x {qty1}   ${item1_total:.2f}")
print(f"{item2_name}    ${price2:.2f} x {qty2}    ${item2_total:.2f}")
print(f"{item3_name}    ${price3:.2f} x {qty3}   ${item3_total:.2f}")
print("-" * 40)
print(f"Subtotal:                 ${subtotal:.2f}")
print(f"Tax (7.5%):               ${tax:.2f}")
print("=" * 40)
print(f"TOTAL:                    ${total:.2f}")
print("=" * 40)