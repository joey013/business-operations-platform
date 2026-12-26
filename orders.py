from employees import get_employee, employees_db


orders_db = []
next_order_id = 1
next_dress_id = 1

def create_order(customer_id):
    global next_order_id

    order_id = next_order_id

    dresses = []
    order = {
        'id': order_id,
        'customer_id': customer_id,
        'dresses': dresses
    }
    next_order_id += 1

    orders_db.append(order)
    print("Order created successfully.")
    return order_id

def get_order(order_id):
    for order in orders_db:
        if order['id'] == order_id:
            return order
    return None

def add_dress(order_id, description, deadline):
    global next_dress_id

    if not description.strip() or not deadline.strip():
        raise ValueError("Description and deadline are required.")

    for order in orders_db:
        if order['id'] == order_id:
            description = description.strip()
            dress_id = next_dress_id
            dress = {
                'id' : dress_id,
                'description' : description,
                'deadline' : deadline,
                'assigned_employees' : [],
                'status' : 'pending'
            }
            order['dresses'].append(dress)
            next_dress_id += 1
            print("Dress added successfully.")
            return dress_id
    print("Order not found.")
    return None

def assign_employee(order_id, dress_id, employee_id):
    order = get_order(order_id)
    if order is None:
        raise ValueError("Order not found.")
    employee = get_employee(employees_db, employee_id)
    if employee is None:
        raise ValueError("Employee not found.")

    for dress in order['dresses']:
        if dress['id'] == dress_id:
            if employee_id in dress['assigned_employees']:
                raise ValueError("Employee is already assigned to this dress.")
            dress['assigned_employees'].append(employee_id)
            print("Employee assigned successfully.")
            return
    raise ValueError("Dress not found.")