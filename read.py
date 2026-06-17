""" basically reads the thing from notepad notepad being a means of storage"""

def read_products():  # This handles reading product data from the file
    """
    Reads product data from the 'products.txt' file and structures each line
    into a list containing product attributes.

    Returns:
        list: A list of products where each product is represented as
              [name (str), brand (str), stock (int), cost (float), origin (str)].
    """
        
    products = []  # Initialize an empty list to store product details
 
    try:
        # Open the file in read mode
        with open("products.txt", "r") as file:
            lines = file.readlines()  # Read all lines into a list

            # Loop through each line from the file
            for line in lines:
                parts = line.split(",")  # Split the line into parts by comma

                if len(parts) == 5:  # Ensure the line has all 5 expected elements
                    name = parts[0]
                    brand = parts[1]
                    stock = int(parts[2])  # Convert stock from string to integer
                    cost = float(parts[3])  # Convert cost from string to float
                    origin = parts[4].replace("\n", "")  # Remove the newline at the end

                    # Add the product as a list to the products list
                    products.append([name, brand, stock, cost, origin])

    except:  # Handle any error, like file not found or wrong data
        print("Error reading the product file.\n")

    return products  # Return the list of products
