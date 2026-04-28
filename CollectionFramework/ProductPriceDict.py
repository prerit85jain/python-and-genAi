def product_price_dict(products, prices):
    return dict(zip(products, prices))

print(product_price_dict(["Laptop", "Phone", "Tablet"], [70000, 30000, 25000]))