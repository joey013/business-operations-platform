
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
        raise ValueError("An employee with this phone number already exists.")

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


def list_employees(is_active=1):
    connection = get_connection()

    try:
        employees = connection.execute("""
            SELECT * FROM employees
            WHERE is_active = ?
            ORDER BY name
        """, (is_active,)).fetchall()

        return [dict(employee) for employee in employees]

    finally:
        connection.close()


def search_employee(search_term, is_active=1):
    search_term = search_term.strip()

    if not search_term:
        return []

    connection = get_connection()

    try:
        employees = connection.execute("""
            SELECT * FROM employees
            WHERE is_active = ?
            AND (
                LOWER(name) LIKE LOWER(?)
                OR phone LIKE ?
                OR LOWER(role) LIKE LOWER(?)
            )
            ORDER BY name
        """, (
            is_active,
            f"%{search_term}%",
            f"%{search_term}%",
            f"%{search_term}%"
        )).fetchall()

        return [dict(employee) for employee in employees]

    finally:
        connection.close()


def update_employee(employee_id, new_phone, new_role):
    new_phone = new_phone.strip()
    new_role = new_role.strip()

    if not new_phone or not new_role:
        raise ValueError("Phone number and role cannot be empty.")

    connection = get_connection()

    try:
        employee = connection.execute("""
            SELECT id FROM employees
            WHERE id = ?
        """, (employee_id,)).fetchone()

        if employee is None:
            raise ValueError("Employee not found.")

        connection.execute("""
            UPDATE employees
            SET phone = ?, role = ?
            WHERE id = ?
        """, (new_phone, new_role, employee_id))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        raise ValueError("This phone number is already registered.")

    finally:
        connection.close()


def deactivate_employee(employee_id):
    connection = get_connection()

    try:
        employee = connection.execute("""
            SELECT id, is_active
            FROM employees
            WHERE id = ?
        """, (employee_id,)).fetchone()

        if employee is None:
            raise ValueError("Employee not found.")

        if employee["is_active"] == 0:
            raise ValueError("Employee is already inactive.")

        connection.execute("""
            UPDATE employees
            SET is_active = 0
            WHERE id = ?
        """, (employee_id,))

        connection.commit()
        return True

    finally:
        connection.close()


def reactivate_employee(employee_id):
    connection = get_connection()

    try:
        employee = connection.execute("""
            SELECT id, is_active
            FROM employees
            WHERE id = ?
        """, (employee_id,)).fetchone()

        if employee is None:
            raise ValueError("Employee not found.")

        if employee["is_active"] == 1:
            raise ValueError("Employee is already active.")

        connection.execute("""
            UPDATE employees
            SET is_active = 1
            WHERE id = ?
        """, (employee_id,))

        connection.commit()
        return True

    finally:
        connection.close()
