import sys

# Store original output destination
original_stdout = sys.stdout

# Program to generate GST
print("----------------------------------------")
print("       SMART ELECTRONICS     ")
print(" DURGAPUR, PASCHIM BARDAHMAN, W.B. ")
print("--------------------------------------")

invoice = input("Enter Invoice Number: ")
name = input("Enter Customer Name: ")
n = int(input("Enter the number of products: "))
gst = float(input("Enter GST rate: "))

product = []
total = 0

for i in range(n):
    print("\nEnter details of product", i + 1)

    item = input("Enter product Name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    amount = qty * price
    total = total + amount
    product.append([item, qty, price, amount])

cgst = total * gst / 200
sgst = total * gst / 200
bill = total + cgst + sgst

# Open invoice.txt for storing output
file = open("invoice.txt", "w")
sys.stdout = file

print("\n--------------------------------------")
print("    TAX INVOICE    ")
print("------------------------------------------")
print("Invoice Number:", invoice)
print("Customer Name:", name)
print("------------------------------------------")
print("Product Qty Price Amount")
print("------------------------------------------")

for i in range(n):
    print(product[i][0], " ", product[i][1], " ",
          product[i][2], " ", product[i][3])

print("------------------------------------------")
print("Total Amount: Rs.", total)
print("CGST: Rs.", cgst)
print("SGST: Rs.", sgst)
print("------------------------------------------")
print("Grand Total: Rs.", bill)
print("------------------------------------------")
print("      THANK YOU! VISIT AGAIN         ")
print("------------------------------------------")

# Restore output and close file
sys.stdout = original_stdout
file.close()

print("\nInvoice successfully saved in invoice.txt")