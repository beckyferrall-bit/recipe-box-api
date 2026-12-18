import sqlite3
from security import hash_password, verify_password

DB_PATH = "recipes.db"  # adjust only if your DB file is named differently


def main():
    # 1. Connect to the database
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # 2. Pick a test user (change this username to one that exists in your users table)
    username = "testuser"

    # 3. Create a hashed password for this user
    plaintext_password = "secret123"  # test password, not a real one
    password_hash = hash_password(plaintext_password)
    print("Generated hash:", password_hash)

    # 4. Update that user’s password_hash in the database
    cur.execute(
        "UPDATE users SET password_hash = ? WHERE username = ?",
        (password_hash, username),
    )
    conn.commit()

    # 5. Read it back to be sure it’s stored
    cur.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cur.fetchone()
    print("Stored hash from DB:", row[0])

    # 6. Verify correct and incorrect passwords
    print("Correct password check:", verify_password(row[0], "secret123"))
    print("Wrong password check:", verify_password(row[0], "wrong-password"))

    conn.close()


if __name__ == "__main__":
    main()