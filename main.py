import sqlite3

conn = sqlite3.connect("feedback.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    rating INTEGER,
    comments TEXT
)
""")

conn.commit()

def add_feedback():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    rating = int(input("Enter rating (1-5): "))
    comments = input("Enter comments: ")

    cursor.execute(
        "INSERT INTO feedback (name, email, rating, comments) VALUES (?, ?, ?, ?)",
        (name, email, rating, comments)
    )
    conn.commit()
    print("Feedback added successfully!")

def view_feedback():
    cursor.execute("SELECT * FROM feedback")
    rows = cursor.fetchall()

    print("\n--- Feedback Records ---")
    for row in rows:
        print(row)

def search_feedback():
    name = input("Enter name to search: ")

    cursor.execute("SELECT * FROM feedback WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()

    print("\n--- Search Results ---")
    for row in rows:
        print(row)

def update_feedback():
    fid = int(input("Enter ID to update: "))
    new_comment = input("Enter new comment: ")

    cursor.execute(
        "UPDATE feedback SET comments = ? WHERE id = ?",
        (new_comment, fid)
    )
    conn.commit()
    print("Feedback updated successfully!")

def delete_feedback():
    fid = int(input("Enter ID to delete: "))

    cursor.execute("DELETE FROM feedback WHERE id = ?", (fid,))
    conn.commit()
    print("Feedback deleted successfully!")

while True:
    print("\n--- Feedback System ---")
    print("1. Add Feedback")
    print("2. View Feedback")
    print("3. Search Feedback")
    print("4. Update Feedback")
    print("5. Delete Feedback")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_feedback()
    elif choice == '2':
        view_feedback()
    elif choice == '3':
        search_feedback()
    elif choice == '4':
        update_feedback()
    elif choice == '5':
        delete_feedback()
    elif choice == '6':
        break
    else:
        print("Invalid choice!")

conn.close()