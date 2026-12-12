
import bcrypt
from db import get_db_connection


def hash_password(password):
    """Hash a password securely using bcrypt."""

    password_bytes = password.encode("utf-8")

    hashed = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed.decode("utf-8")


def create_admin(username, email, password):
    """Create a new administrator account."""

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        password_hash = hash_password(password)

        query = """
            INSERT INTO admins (username, email, password_hash)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (username, email, password_hash)
        )

        connection.commit()

        return cursor.lastrowid

    except Exception:
        if connection and connection.is_connected():
            connection.rollback()
        raise

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


def authenticate_admin(username, password):
    """Verify administrator login credentials."""

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT id, username, email, password_hash
            FROM admins
            WHERE username = %s
            AND status = 'ACTIVE'
        """

        cursor.execute(query, (username,))

        admin = cursor.fetchone()

        if admin is None:
            return None

        password_matches = bcrypt.checkpw(
            password.encode("utf-8"),
            admin["password_hash"].encode("utf-8")
        )

        if password_matches:
            return {
                "id": admin["id"],
                "username": admin["username"],
                "email": admin["email"]
            }

        return None

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
