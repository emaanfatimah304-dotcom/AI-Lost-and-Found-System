
import sqlite3

# Database file name
DB_NAME = "lost_found.db"


# 1. DATABASE CONNECTION
def connect_db():
    conn = sqlite3.connect(DB_NAME)
    return conn


# 2. CREATE DATABASE TABLES
def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    # Lost Items Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lost_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            location TEXT NOT NULL,
            date TEXT,
            image TEXT
        )
    """)

    # Found Items Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS found_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            location TEXT NOT NULL,
            date TEXT,
            image TEXT
        )
    """)

    conn.commit()
    conn.close()


# 3. INSERT LOST ITEM
def insert_lost_item(name, category, description,
                     location, date, image=""):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO lost_items
        (item_name, category, description, location, date, image)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, category, description, location, date, image))

    conn.commit()
    conn.close()


# 4. INSERT FOUND ITEM
def insert_found_item(name, category, description,
                      location, date, image=""):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO found_items
        (item_name, category, description, location, date, image)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, category, description, location, date, image))

    conn.commit()
    conn.close()


# 5. GET ALL LOST ITEMS
def get_lost_items():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM lost_items")

    records = cursor.fetchall()

    conn.close()
    return records


# 6. GET ALL FOUND ITEMS
def get_found_items():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM found_items")

    records = cursor.fetchall()

    conn.close()
    return records


# 7. DELETE LOST ITEM
def delete_lost_item(item_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM lost_items WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()


# 8. DELETE FOUND ITEM
def delete_found_item(item_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM found_items WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()


# 9. UPDATE LOST ITEM
def update_lost_item(item_id, name, category,
                     description, location, date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE lost_items
        SET item_name = ?, category = ?, description = ?,
            location = ?, date = ?
        WHERE id = ?
    """, (name, category, description, location, date, item_id))

    conn.commit()
    conn.close()


# 10. UPDATE FOUND ITEM
def update_found_item(item_id, name, category,
                      description, location, date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE found_items
        SET item_name = ?, category = ?, description = ?,
            location = ?, date = ?
        WHERE id = ?
    """, (name, category, description, location, date, item_id))

    conn.commit()
    conn.close()


# 11. INITIALIZE DATABASE
if __name__ == "__main__":

    create_tables()

    print("Database connected successfully!")

    print("Lost Items table created successfully!")

    print("Found Items table created successfully!")
