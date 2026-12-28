import sqlite3
from database import get_connection
from phone_validation import validate_phone


def add_customer(name, phone, country_code):
    name = name.strip()
    phone = phone.strip()

    if not name or not phone:
        raise ValueError("Please provide both name and phone number.")

    phone = validate_phone(phone, country_code)

    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO customers (name, phone)
            VALUES (?, ?)
        """, (name, phone))

        connection.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError:
        raise ValueError("Customer with this phone number already exists.")

    finally:
        connection.close()

def get_customer(customer_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM customers WHERE id = ?",
            (customer_id,)
        )
        customer = cursor.fetchone()

        return dict(customer) if customer else None
    finally:
        connection.close()


def get_customers():
    connection = get_connection()

    try:
        customers = connection.execute("""
            SELECT * FROM customers
            WHERE is_active = 1
            ORDER BY name
        """).fetchall()

        return [dict(customer) for customer in customers]

    finally:
        connection.close()



def search_customer(search_term, is_active=1):

    search_term = search_term.strip()

    if not search_term:
        return []

    connection = get_connection()

    try:
        customers = connection.execute("""
            SELECT * FROM customers
            WHERE is_active = ?
            AND (
                LOWER(name) LIKE LOWER(?)
                OR phone LIKE ?
            )
            ORDER BY name
        """, (
            is_active,
            f"%{search_term}%",
            f"%{search_term}%"
        )).fetchall()

        return [dict(customer) for customer in customers]

    finally:
        connection.close()


def update_customer(customer_id, new_phone, country_code):

    if not new_phone:
        raise ValueError("Phone number cannot be empty.")

    if not customer_id:
            raise ValueError("Customer ID cannot be empty")

    new_phone = new_phone.strip()
    new_phone = validate_phone(new_phone, country_code)
    
    connection = get_connection()

    try:
        customer = connection.execute(
            "SELECT * FROM customers WHERE id = ?",

        (customer_id,)
        ).fetchone()

        if customer is None:
            raise ValueError("Customer not Found")

        connection.execute("""
            UPDATE customers
            SET phone = ?
            WHERE id = ?
        """, (new_phone, customer_id)
        )

        connection.commit()

        success_msg = "Phone number updated"

        return success_msg

    except sqlite3.IntegrityError:
        raise ValueError("This phone number is already registered.")

    finally:
        connection.close()


def delete_customer(customer_id):
    connection = get_connection()

    try:
        customer = connection.execute("""
            SELECT id, is_active
            FROM customers
            WHERE id = ?
        """, (customer_id,)).fetchone()

        if customer is None:
            raise ValueError("Customer not found.")

        if customer["is_active"] == 0:
            raise ValueError("Customer is already inactive.")

        connection.execute("""
            UPDATE customers
            SET is_active = 0
            WHERE id = ?
        """, (customer_id,))

        connection.commit()
        return True

    finally:
        connection.close()

def reactivate_customer(customer_id):

    connection = get_connection()

    try:
        customer = connection.execute("""
            SELECT id, is_active
            FROM customers
            WHERE id = ?
        """, (customer_id,)).fetchone()

        if customer is None:
            raise ValueError("Customer not found.")

        if customer["is_active"] == 1:
            raise ValueError("Customer is already active.")

        connection.execute("""
            UPDATE customers
            SET is_active = 1
            WHERE id = ?
        """, (customer_id,))

        connection.commit()

        return True

    finally:
        connection.close()

    



