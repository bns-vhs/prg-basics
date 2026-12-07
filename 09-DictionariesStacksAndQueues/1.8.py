price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

for item, price in price_list.items():
    print(f"{item}: ${price}")

for price in price_list.values():
    total_price = sum(price_list.values())
print(f"Total Price before discount: ${total_price}")

discount = 0.1
print(f"After {(discount * 100):2.0f}% discount the prices are:")
for item, price in price_list.items():
    discounted_price = price * (1 - discount)

    print(f" {item}: ${discounted_price:.2f}")

    total_discounted= sum(price_list.values()) * (1 - discount)
print(f"Total Price after discount: ${total_discounted:.2f}")