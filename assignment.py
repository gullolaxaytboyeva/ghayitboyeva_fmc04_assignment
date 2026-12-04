stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount

def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'product: amount'")
    product_part, amount_part = line.split(":")
    product = product_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, product, amount)
    return (product, amount)

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        product, amount = sale_record
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown product {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for product, count in sold.items():
        print(f"  {product}: {count}")

    
    best_product = None
    best_count = 0
    for product, count in sold.items():
        if count > best_count:
            best_product = product
            best_count = count
            
    print(f"Best seller: {best_product} ({best_count} pieces)")


out_of_stock = []
for product, count in stock.items():
    if count == 0:
        out_of_stock.append(product)

if len(out_of_stock) > 0:
    print("Out of stock: " + ", ".join(out_of_stock))
else:
    print("Out of stock: none")
