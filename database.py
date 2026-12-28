import sqlite3


def get_connection():
    connection = sqlite3.connect("business.db")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_tables():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                phone TEXT NOT NULL UNIQUE,
                is_active INTEGER NOT NULL DEFAULT 1
            )
        """)

        # CREATE TABLE IF NOT EXISTS does not update an existing table.
        # Check whether the is_active column needs to be added.
        customer_columns = connection.execute(
            "PRAGMA table_info(customers)"
        ).fetchall()

        column_names = [column["name"] for column in customer_columns]

        if "is_active" not in column_names:
            connection.execute("""
                ALTER TABLE customers
                ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    role TEXT NOT NULL,
                    is_active INTEGER NOT NULL DEFAULT 1
        """)
        employee_columns = connection.execute(
            "PRAGMA table_info(employees)"
).fetchall()

        employee_column_names = [
            column["name"] for column in employee_columns
]

        if "is_active" not in employee_column_names:
            connection.execute("""
                ALTER TABLE employees
                ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers(id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS dresses (
                id INTEGER PRIMARY KEY,
                order_id INTEGER NOT NULL,
                description TEXT NOT NULL,
                deadline TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                FOREIGN KEY (order_id) REFERENCES orders(id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS dress_assignments (
                id INTEGER PRIMARY KEY,
                dress_id INTEGER NOT NULL,
                employee_id INTEGER NOT NULL,
                assigned_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (dress_id) REFERENCES dresses(id),
                FOREIGN KEY (employee_id) REFERENCES employees(id),

                UNIQUE (dress_id, employee_id)
            )
        """)

        connection.commit()

    finally:
        connection.close()


def get_dashboard_stats():
    connection = get_connection()

    try:
        stats = connection.execute("""
            SELECT
                (SELECT COUNT(*)
                 FROM customers
                 WHERE is_active = 1) AS active_customers,

                (SELECT COUNT(*)
                 FROM employees) AS total_employees,

                (SELECT COUNT(*)
                 FROM orders
                 WHERE EXISTS (
                     SELECT 1
                     FROM dresses
                     WHERE dresses.order_id = orders.id
                       AND dresses.status != 'completed'
                 )) AS active_orders,

                (SELECT COUNT(*)
                 FROM dresses
                 WHERE status = 'pending') AS pending_dresses
        """).fetchone()

        return dict(stats)

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
    print("Database tables created successfully!")
