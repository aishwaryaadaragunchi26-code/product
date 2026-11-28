name = input("Enter a customer name:")
product = input("Enter a product name:")
days = int(input("Enter number of days:"))

if days <= 7:
    print("Product is eligible")
else:
    print("Product is not eligible")

print("Customer Name", name)
print("Product Name", product)