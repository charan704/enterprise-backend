employees = [
    {
        "id": 1,
        "name": "Sumanth",
        "department": "AI"
    }
]


def get_all_employees():
    return employees


def add_employee(employee):
    employees.append(employee)
    return employee