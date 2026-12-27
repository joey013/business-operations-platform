
import sqlite3
from database import get_connection


def add_employee(name, phone, role):
    name = name.strip()
    phone = phone.strip()
    role = role.strip()

    if not name or not phone or not role:
        raise ValueError("Please provide name, phone number, and role.")

    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO employees (name, phone, role)
            VALUES (?, ?, ?)
        """, (name, phone, role))

        connection.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        raise ValueError(
            "An employee with this phone number already exists."
        )

    finally:
        connection.close()


def get_employee(employee_id):
    connection = get_connection()

    try:
        employee = connection.execute("""
            SELECT * FROM employees
            WHERE id = ?
        """, (employee_id,)).fetchone()

        return dict(employee) if employee else None

    finally:
        connection.close()


def list_employees():
    connection = get_connection()

    try:
        employees = connection.execute("""
            SELECT * FROM employees
            ORDER BY name
        """).fetchall()

        return [dict(employee) for employee in employees]

    finally:
        connection.close()


def search_employee(search_term):
    search_term = search_term.strip()

    if not search_term:
        return []

    connection = get_connection()

    try:
        employees = connection.execute("""
            SELECT * FROM employees
            WHERE LOWER(name) LIKE LOWER(?)
               OR phone = ?
               OR LOWER(role) LIKE LOWER(?)
            ORDER BY name
        """, (
            f"%{search_term}%",
            search_term,
            f"%{search_term}%"
        )).fetchall()

        return [dict(employee) for employee in employees]

    finally:
        connection.close()
