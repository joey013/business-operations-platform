from employees import get_employee, employees_db
from customers import get_customer, customers_db


orders_db = []
next_order_id = 1
next_dress_id = 1

def create_order(customer_id):
    global next_order_id

    if not get_customer(customers_db, customer_id):
        raise ValueError("Customer not found.")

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
    
    if not get_order(order_id):
        raise ValueError("Order not found.")

    if not description.strip() or not deadline.strip():
        raise ValueError("Description and deadline are required.")

    for order in orders_db:
        if order['id'] == order_id:
            description = description.strip()
            deadline = deadline.strip()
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

def update_dress_status(order_id, dress_id, status):

    if not get_order(order_id):
        raise ValueError("Order not found.")

    allowed_statuses = ['pending', 'in progress', 'completed']

    new_status = status.strip().lower()

    if new_status not in allowed_statuses:
        raise ValueError(f"Invalid status.")
    order = get_order(order_id)
    
    for dress in order['dresses']:
        if dress['id'] == dress_id:
            dress['status'] = new_status
            print("Dress status updated successfully.")
            return True
    raise ValueError("Dress not found.")

def view_orders():
    if not orders_db:
        print("No orders were found")
        return
    
    for order in orders_db:
        print(f"Order ID: {order['id']}, Customer ID: {order['customer_id']}")

        for dress in order['dresses']:
            print(f"Dress ID: {dress['id']}, Description: {dress['description']}, Deadline: {dress['deadline']}, Status: {dress['status']}, Assigned employees: {dress['assigned_employees']}")


if __name__ == "__main__":
    order_id = create_order(1)

    dress_id = add_dress(
        order_id,
        "Royal blue evening gown",
        "2027-01-15"
    )

    assign_employee(order_id, dress_id, 1)

    update_dress_status(order_id, dress_id, "in progress")

    view_orders()