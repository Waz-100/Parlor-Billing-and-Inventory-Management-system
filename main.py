"""
Main runner script for the WeCare(fr) Inventory System.
Handles selling, restocking, and adding products via menu interface.
"""

from read import read_products 
from operation import sell_product, restock_product, add_product

# Reload products each time from the file
products = read_products()

while True:# infinite loop ensures code runs forever until told to stop
    print("\n==== WeCare(fr) Inventory System =====")
    print("1. Sell Product")
    print("2. Restock Product")
    print("3. Add Product")
    print("4. Exit")
    option = input("Select an option: ")

    if option == "1":# goes through option
        sell_product(products)
    elif option == "2":
        restock_product(products)
    elif option == "3":
        add_product(products)
    elif option == "4":
        f = open("products.txt", "w")
        for p in products:
            line = p[0] + "," + p[1] + "," + str(p[2]) + "," + str(p[3]) + "," + p[4]
        f.write(line + "\n")  # Added newline so each product is on its own line
        f.close()

        break 
    else:
        print("Invalid choice.\n")



