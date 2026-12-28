import sqlite3
from database import get_connection
from datetime import date, timedelta


def create_order(customer_id):
    connection = get_connection()

    try:
        # Make sure the customer exists and is active.
        customer = connection.execute("""
            SELECT id FROM customers
            WHERE id = ? AND is_active = 1
        """, (customer_id,)).fetchone()

        if customer is None:
            raise ValueError("Customer not found or inactive.")

        cursor = connection.execute("""
            INSERT INTO orders (customer_id)
            VALUES (?)
        """, (customer_id,))

        order_id = cursor.lastrowid

        connection.commit()
        return order_id

    finally:
        connection.close()


def create_order_with_dresses(customer_id, dresses):
    if not dresses:
        raise ValueError("An order must contain at least one dress.")

    connection = get_connection()

    try:
        customer = connection.execute("""
            SELECT id FROM customers
            WHERE id = ? AND is_active = 1
        """, (customer_id,)).fetchone()

        if customer is None:
            raise ValueError("Customer not found or inactive.")

        # Create the order.
        cursor = connection.execute("""
            INSERT INTO orders (customer_id)
            VALUES (?)
        """, (customer_id,))

        order_id = cursor.lastrowid

        # Add every dress to that order.
        for dress in dresses:
            description = dress["description"].strip()
            deadline = dress["deadline"].strip()

            if not description or not deadline:
                raise ValueError(
                    "Every dress needs a description and deadline."
                )

            try:
                deadline = date.fromisoformat(deadline).isoformat()
            except ValueError:
                raise ValueError(
                    "Deadlines must use YYYY-MM-DD format."
                )

            connection.execute("""
                INSERT INTO dresses (
                    order_id,
                    description,
                    deadline
                )
                VALUES (?, ?, ?)
            """, (order_id, description, deadline))

        # Save everything together.
        connection.commit()

        return order_id

    finally:
        connection.close()



def get_order(order_id):
    connection = get_connection()

    try:
        order = connection.execute("""
            SELECT * FROM orders
            WHERE id = ?
        """, (order_id,)).fetchone()

        if order is None:
            return None

        order = dict(order)

        dresses = connection.execute("""
            SELECT * FROM dresses
            WHERE order_id = ?
            ORDER BY id
        """, (order_id,)).fetchall()

        order["dresses"] = []

        for dress in dresses:
            dress = dict(dress)

            assignments = connection.execute("""
                SELECT employees.id, employees.name,
                       employees.phone, employees.role
                FROM dress_assignments
                JOIN employees
                ON dress_assignments.employee_id = employees.id
                WHERE dress_assignments.dress_id = ?
                ORDER BY employees.name
            """, (dress["id"],)).fetchall()

            dress["assigned_employees"] = [
                dict(employee) for employee in assignments
            ]

            order["dresses"].append(dress)

        return order

    finally:
        connection.close()


def add_dress(order_id, description, deadline):
    description = description.strip()
    deadline = deadline.strip()

    if not description or not deadline:
        raise ValueError("Description and deadline are required.")

    connection = get_connection()

    try:
        order = connection.execute("""
            SELECT id FROM orders
            WHERE id = ?
        """, (order_id,)).fetchone()

        if order is None:
            raise ValueError("Order not found.")

        cursor = connection.execute("""
            INSERT INTO dresses (order_id, description, deadline)
            VALUES (?, ?, ?)
        """, (order_id, description, deadline))

        dress_id = cursor.lastrowid

        connection.commit()
        return dress_id

    finally:
        connection.close()


def assign_employee(order_id, dress_id, employee_id):
    connection = get_connection()

    try:
        # Confirm that the dress belongs to this order.
        dress = connection.execute("""
            SELECT id FROM dresses
            WHERE id = ? AND order_id = ?
        """, (dress_id, order_id)).fetchone()

        if dress is None:
            raise ValueError("Dress not found in this order.")

        # Confirm that the employee exists.
        employee = connection.execute("""
            SELECT id FROM employees
            WHERE id = ? AND is_active = 1
        """, (employee_id,)).fetchone()

        if employee is None:
            raise ValueError("Employee not found.")

        connection.execute("""
            INSERT INTO dress_assignments (dress_id, employee_id)
            VALUES (?, ?)
        """, (dress_id, employee_id))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        raise ValueError("Employee is already assigned to this dress.")

    finally:
        connection.close()


def update_dress_status(order_id, dress_id, status):
    allowed_statuses = [
        "pending",
        "in progress",
        "completed"
    ]

    if not isinstance(status, str):
        raise ValueError("Invalid status.")

    new_status = status.strip().lower()

    if new_status not in allowed_statuses:
        raise ValueError("Invalid status.")

    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE dresses
            SET status = ?
            WHERE id = ? AND order_id = ?
        """, (new_status, dress_id, order_id))

        if cursor.rowcount == 0:
            raise ValueError("Dress not found in this order.")

        connection.commit()
        return True

    finally:
        connection.close()


def view_orders():
    connection = get_connection()

    try:
        orders = connection.execute("""
            SELECT 
                orders.*,
                customers.name AS customer_name,
                customers.phone AS customer_phone
            FROM orders
            JOIN customers
              ON orders.customers_id = customers.id
            ORDER BY orders.id DESC
        """).fetchall()

        all_orders = []

        for order in orders:
            order_id = order["id"]

            order_data = dict(order)
            order_data["dresses"] = []

            dresses = connection.execute("""
                SELECT * FROM dresses
                WHERE order_id = ?
                ORDER BY id
            """, (order_id,)).fetchall()

            for dress in dresses:
                dress_data = dict(dress)

                employees = connection.execute("""
                    SELECT employees.id, employees.name,
                           employees.phone, employees.role
                    FROM dress_assignments
                    JOIN employees
                    ON dress_assignments.employee_id = employees.id
                    WHERE dress_assignments.dress_id = ?
                    ORDER BY employees.name
                """, (dress["id"],)).fetchall()

                dress_data["assigned_employees"] = [
                    dict(employee) for employee in employees
                ]

                order_data["dresses"].append(dress_data)

            all_orders.append(order_data)

        return all_orders

    finally:
        connection.close()


def get_upcoming_deadlines():
    today = date.today()
    last_day = today + timedelta(days=7)

    connection = get_connection()

    try:
        dresses = connection.execute("""
            SELECT
                dresses.id,
                dresses.description,
                dresses.deadline,
                dresses.status,
                customers.name AS customer_name,
                orders.id AS order_id
            FROM dresses
            JOIN orders
                ON dresses.order_id = orders.id
            JOIN customers
                ON orders.customer_id = customers.id
            WHERE dresses.status != 'completed'
            AND date(dresses.deadline) <= ?
            ORDER BY date(dresses.deadline) ASC
        """, (last_day.isoformat(),)).fetchall()

        results = []

        for dress in dresses:
            dress = dict(dress)

            deadline = date.fromisoformat(dress["deadline"])
            days_left = (deadline - today).days

            if days_left < 0:
                label = f"Overdue by {abs(days_left)} days"
            elif days_left == 0:
                label = "Due today"
            else:
                label = f"Due in {days_left} days"

            dress["days_left"] = days_left
            dress["deadline_label"] = label

            results.append(dress)

        return results

    finally:
        connection.close()

