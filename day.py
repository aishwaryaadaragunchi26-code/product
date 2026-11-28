name = input("Enter a customer name:", Aishu)
product = input("Enter a product name:", Bag)
days = int(input("Enter number of days:", 3))

if days <= 7:
    print("Product is eligible")
else:
    print("Product is not eligible")

print("Customer Name", name)
print("Product Name", product)