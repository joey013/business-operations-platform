import sqlite3

def get_connection():
    connection = sqlite3.connect('business.db')
    connection.execute('PRAGMA foreign_keys = ON;')
    return connection

def create_tables():
    connection = get_connection()

    try:
        connection.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE
        )
        """)

        connection.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL
        )
        """)

        connection.execute("""
                CREATE TABLE IF NOT EXISTS orders(
                    id INTEGER PRIMARY KEY,
                    customer_id INTEGER NOT NULL,
                    created_at TEXT NOT NULL DEFAULT
        CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) 
        REFERENCES customers(id)
                )
                """)

        connection.execute("""
                        CREATE TABLE IF NOT EXISTS dresses(
                            id INTEGER PRIMARY KEY,
                            order_id INTEGER NOT NULL,
                            description TEXT NOT NULL,
                            deadline TEXT NOT NULL,
                            status TEXT NOT NULL DEFAULT 'pending',
                            FOREIGN KEY (order_id) 
                REFERENCES orders(id)
                        )
                        """)

        connection.execute("""
                        CREATE TABLE IF NOT EXISTS dress_assignments(
                            id INTEGER PRIMARY KEY,
                            dress_id INTEGER NOT NULL,
                            employee_id INTEGER NOT NULL,
                            assigned_at TEXT NOT NULL DEFAULT
                        CURRENT_TIMESTAMP,
                            FOREIGN KEY (dress_id) 
                        REFERENCES dresses(id)
                            FOREIGN KEY (employee_id) 
                        REFERENCES employees(id)
                            UNIQUE (dress_id, employee_id)
                                )
                                """)
        

        connection.commit()

    finally:
        connection.close()

if __name__ == "__main__":
    create_tables()
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()

    connection = get_connection()

    try:
        # 1. List all tables
        print("\nTABLES:")

        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
        """).fetchall()

        print(tables)

        # 2. Display columns in each table
        for table in ("customers", "employees", "orders", "dresses", "dress_assignments"):
            print(f"\n{table.upper()} COLUMNS:")

            columns = connection.execute(
                f"PRAGMA table_info({table})"
            ).fetchall()

            for column in columns:
                print(column)

        # 3. Display dress assignment table definition
        print("\nASSIGNMENT TABLE DEFINITION:")

        definition = connection.execute("""
            SELECT sql
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'dress_assignments'
        """).fetchone()

        print(definition)

        # 4. Check foreign keys
        print("\nFOREIGN KEYS:")

        foreign_keys = connection.execute("""
            PRAGMA foreign_key_list(dress_assignments)
        """).fetchall()

        for key in foreign_keys:
            print(key)

        # 5. Check unique indexes
        print("\nUNIQUE INDEXES:")

        indexes = connection.execute("""
            PRAGMA index_list(dress_assignments)
        """).fetchall()

        for index in indexes:
            print(index)

    finally:
        connection.close()
