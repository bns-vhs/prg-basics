import csv


with open('clothing.csv', 'r', newline='') as file:
    products = csv.DictReader(file)
    for product in products:
        if float(product['Price']) < 60 and int(product['Stock_Quantity']) < 40:
            print(
                f"{product['Product_ID']}, {product['Product_Name']}, "
                f"{product['Category']}, {product['Size']}, "
                f"{product['Color']}, {product['Price']}, "
                f"{product['Stock_Quantity']}"
            )