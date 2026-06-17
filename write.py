import datetime  # For getting the current date and time

""" this is for the writing and storing it in another file part"""


def write_bill(customer, product, quantity, free_items, unit_price, total):
    """
    Generates a detailed purchase bill for a customer, prints it, and writes it to a file.

    Parameters:
        customer (str): Name of the customer.
        product (str): Product purchased.
        quantity (int): Quantity bought.
        free_items (int): Number of free items given.
        unit_price (float): Price per unit of the product.
        total (float): Total bill amount after discounts.

    Returns:
        None
    """
    time = datetime.datetime.now()  # Get the current date and time

    bill = ""  # Start with an empty bill string
    bill += "\n======= WeCare Skincare =======\n"
    bill += "Customer:\t" + customer + "\n"
    bill += "Product:\t" + product + "\n"
    bill += "Bought:\t" + str(quantity) + "\n"
    bill += "Free:\t" + str(free_items) + "\n"
    bill += "Price per unit:\t" + str(unit_price) + "\n"
    bill += "Total:\t" + str(total) + "\n"

    # Format the date and time as part of the bill
    bill += "Date:\t" + str(time.year) + "-" + str(time.month) + "-" + str(time.day) + "_" + str(time.hour) + "-" + str(time.minute) + "-" + str(time.second) + "\n"
    bill += "===============================\n"

    print(bill)  # Display the bill in the terminal

    # Create a unique filename using customer name and timestamp
    filename = "bill_" + customer + "_" + str(time.year) + "-" + str(time.month) + "-" + str(time.day) + "_" + str(time.hour) + "-" + str(time.minute) + "-" + str(time.second) + ".txt"

    # Write the bill to a new file
    f = open(filename, "w")
    f.write(bill)
    f.close()


def write_restock(supplier, product, added):
    """
    Generates a restock invoice for the supplier and writes it to a file with timestamp.

    Parameters:
        supplier (str): Name of the supplier or vendor.
        product (str): Product that was restocked.
        added (int): Quantity of the product that was added to the stock.

    Returns:
        None
    """
    time = datetime.datetime.now()  # Get current date and time

    restock = ""  # Start with an empty restock string
    restock += "\n======= Restock Invoice =======\n"
    restock += "Supplier:\t" + supplier + "\n"
    restock += "Product:\t" + product + "\n"
    restock += "Added:\t" + str(added) + "\n"

    # Add date and time to invoice
    restock += "Date:\t" + str(time.year) + "-" + str(time.month) + "-" + str(time.day) + "_" + str(time.hour) + "-" + str(time.minute) + "-" + str(time.second) + "\n"
    restock += "===============================\n"

    print(restock)  # Display the restock invoice

    # Create a unique filename using supplier name and timestamp
    filename = "restock_" + supplier + "_" + str(time.year) + "-" + str(time.month) + "-" + str(time.day) + "_" + str(time.hour) + "-" + str(time.minute) + "-" + str(time.second) + ".txt"

    # Write the restock info to a file
    f = open(filename, "w")
    f.write(restock)
    f.close()
