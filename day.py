name = input("Enter a customer name:")
product = input("Ente a product name:")
days = input("Enter number of days:")
if days <= 7:
    print("Product is eligible")
else:
    print("Product is not eligible")

print("Customer Name", name)
print("Product Name", product)