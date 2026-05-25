products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000
    }
]


def get_all_products():
    return products


def add_product(product):
    products.append(product)
    return product