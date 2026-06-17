from write import write_bill, write_restock
from read import read_products


def alpha(i):# function to check if its alphabetic or not 
    """
    Checks if the given string contains only alphabetic characters.

    Parameters:
        i (str): Input string.

    Returns:
        bool: True if alphabetic, False otherwise.
    """
    for letter in i:
        if letter not in ("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            return False
    return i != "" 

def num(j):# function to check if its numeric or not 

    for letter in j :
        if letter not in ("0123456789"):
            return False
    return j != ""



"""
so this part is where all the process happens 
and stuff like selling , restocking and adding new products

"""






def sell_product(products):  # this handles the selling part 
    """
    Checks if the given string contains only numeric digits.

    Parameters:
        j (str): Input string.

    Returns:
        bool: True if numeric, False otherwise.
    """

    name = input("\nEnter customer name: ")# askes the customers name
    if not alpha(name):
        print("Invalid name.\n")
        return

    print("\nAvailable Products:\n") # printa what is available in the stock right now 
    for i in range(len(products)):
        print(str(i + 1) + ".\t" + products[i][0] + "\tStock: " + str(products[i][2]))

    choice = input("Select product number: ")
    if not num(choice):
        print("Invalid input.\n") # entering the products number 
        return
    index = int(choice) - 1
    if index < 0 or index >= len(products):
        print("Product not found.\n") # converting string choice to int and assign it to new variable 
        return

    qty = input("Enter quantity to buy: ") # asking for quantity 
    if not num(qty):
        print("Invalid quantity.\n")
        return
    
    qty = int(qty) #typecasting qty into int 
    if qty > products[index][2]:
        print("Not enough stock.\n")
        return

    free = qty // 4 # formula to calculate free stuff
    price = products[index][3] * 3 #fetches the price and mulitples with 3 
    total = price * (qty - free) #basic calaculation to get total
    products[index][2] -= qty # upadte in stock after sales

    write_bill(name, products[index][0], qty, free, price, total) # calling the function of write 


def restock_product(products): # handles restock
    """
    Handles the restocking process: updates product stock
    and creates a restock invoice.

    Parameters:
        products (list): List of current product entries.

    Returns:
        None
    """

    name = input("Enter supplier name: ") # same but this time it askes suppliers name 
    if not alpha(name):
        print("Invalid name.\n")
        return

    print("\nProducts:\n") #display products 
    for i in range(len(products)):
        print(str(i + 1) + ".\t" + products[i][0] + "\tStock: " + str(products[i][2]))

    choice = input("Select product number: ")
    if not num(choice):
        print("Invalid input.\n")
        return
    
    choice = int(choice) - 1
    if choice < 0 or choice >= len(products):
        print("Product not found.\n")
        return

    qty = input("Enter quantity to add: ")
    if not num(qty):
        print("Invalid quantity.\n")
        return
    qty = int(qty)
    products[choice][2] += qty

    write_restock(name, products[choice][0], qty)#calling out the restokc function of write.py


def add_product(products):# handles adding new product
    """
    Allows user to add a new product to the inventory.
    Validates input fields and appends to product list.

    Parameters:
        products (list): List of current product entries.

    Returns:
        None
    """
    print("\n+++++Add Product+++++")
    """
    all this are basically entering the data which will be added in to product.txt later
    """
    name = input("Enter the products name: ")
    if not alpha(name):
        print("invalid name")
        return
    
    brand = input("Enter the brand you want stuff from: ")
    if not alpha(brand):
        print("Invaild brand")
        return 
    
    stock = input("enter how much you want: ")
    if num(stock):
        stock = int(stock)
    else:
        print("enter a number")

    cost = input("Set the desire products price: ")
    if num(cost):
        cost = float(cost)
    else:
        print("Please set the price in numeric value")
    


    origin = input("Enter the origin of this product: ")
    if not alpha(origin):
        print("please enter the orgin in alphabet")
        return 

    products.append([name,brand,stock,cost,origin]) 
    print("product",name,"Succefully added")


    

    


