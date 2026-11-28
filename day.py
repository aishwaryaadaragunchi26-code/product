import sys
name = sys.argv[1]
product = sys.argv[2]
days = sys.argv[3]
if (days <= 7):
    print("Product is eligible")
else:
    print("Product is not eligible")

print("Customer Name", name)
print("Product Name", product)