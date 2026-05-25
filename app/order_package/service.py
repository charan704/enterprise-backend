orders = [
    {
        "id": 1,
        "product_name": "Laptop",
        "quantity": 2
    }
]


def get_all_orders():
    return orders


def add_order(order):
    orders.append(order)
    return order