
import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_db_connection():
    """Establish and return a MySQL database connection."""

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            connection_timeout=5
        )

        if connection.is_connected():
            return connection

        raise RuntimeError("Could not establish database connection.")

    except (Error, ValueError) as error:
        raise RuntimeError(
            f"Database connection failed: {error}"
        ) from error


# ==========================================
# DASHBOARD
# ==========================================

def get_dashboard_data():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                (SELECT COUNT(*) FROM users)
                    AS total_users,

                (SELECT COUNT(*) FROM managed_databases)
                    AS total_databases,

                (SELECT COUNT(*)
                 FROM access_requests
                 WHERE status = 'PENDING')
                    AS pending_requests,

                (SELECT COUNT(*)
                 FROM access_grants
                 WHERE status = 'ACTIVE'
                 AND (expiry_date IS NULL OR expiry_date > NOW()))
                    AS active_grants,

                (SELECT COUNT(*)
                 FROM security_risks
                 WHERE status IN ('OPEN', 'IN_PROGRESS'))
                    AS open_risks,

                (SELECT COUNT(*)
                 FROM access_grants
                 WHERE status = 'ACTIVE'
                 AND expiry_date IS NOT NULL
                 AND expiry_date > NOW()
                 AND expiry_date <= DATE_ADD(NOW(), INTERVAL 7 DAY))
                    AS expiring_soon,

                (SELECT COUNT(*)
                 FROM access_grants
                 WHERE status = 'ACTIVE'
                 AND expiry_date IS NOT NULL
                 AND expiry_date <= NOW())
                    AS expired_grants
        """)

        stats = cursor.fetchone()

        cursor.execute("""
            SELECT
                al.action,
                al.entity_type,
                al.description,
                al.created_at,
                a.username
            FROM audit_logs al
            LEFT JOIN admins a
                ON al.admin_id = a.id
            ORDER BY al.created_at DESC
            LIMIT 8
        """)

        recent_activity = cursor.fetchall()

        return {
            "stats": stats,
            "recent_activity": recent_activity
        }

    finally:
        cursor.close()
        connection.close()


# ==========================================
# USER MANAGEMENT
# ==========================================

def get_all_users():
    """Retrieve all registered users with department names."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                u.id,
                u.name,
                u.email,
                u.department_id,
                d.department_name,
                u.status,
                u.created_at
            FROM users u
            LEFT JOIN departments d
                ON u.department_id = d.id
            ORDER BY u.created_at DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def create_user(name, email, department_id):
    """Register a new employee."""

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (name, email, department_id)
            VALUES (%s, %s, %s)
        """, (name, email, department_id))

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_user(user_id, name, email, department_id):
    """Update employee information."""

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE users
            SET name = %s,
                email = %s,
                department_id = %s
            WHERE id = %s
        """, (name, email, department_id, user_id))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_user_status(user_id, status):
    """Activate or deactivate an employee."""

    if status not in ("ACTIVE", "INACTIVE"):
        raise ValueError("Invalid user status.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE users
            SET status = %s
            WHERE id = %s
        """, (status, user_id))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# ==========================================
# DEPARTMENT MANAGEMENT
# ==========================================

def get_all_departments():
    """Retrieve all departments with their details."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                id,
                department_name,
                description,
                status,
                created_at
            FROM departments
            ORDER BY department_name
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def create_department(department_name, description):
    """Register a new department."""

    department_name = department_name.strip()
    description = description.strip() if description else None

    if not department_name:
        raise ValueError("Department name cannot be empty.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO departments (department_name, description)
            VALUES (%s, %s)
        """, (department_name, description))

        connection.commit()
        return cursor.lastrowid

    except mysql.connector.IntegrityError:
        connection.rollback()
        raise ValueError("This department already exists.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_department(department_id, department_name, description):
    """Update department information."""

    department_name = department_name.strip()
    description = description.strip() if description else None

    if not department_name:
        raise ValueError("Department name cannot be empty.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE departments
            SET department_name = %s,
                description = %s
            WHERE id = %s
        """, (department_name, description, department_id))

        connection.commit()

    except mysql.connector.IntegrityError:
        connection.rollback()
        raise ValueError("Another department already uses this name.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def update_department_status(department_id, status):
    """Activate or deactivate a department."""

    if status not in ("ACTIVE", "INACTIVE"):
        raise ValueError("Invalid department status.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE departments
            SET status = %s
            WHERE id = %s
        """, (status, department_id))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# ==========================================
# DATABASE MANAGEMENT
# ==========================================

def get_all_databases():
    """Fetch all managed databases with their owner details."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                md.id,
                md.database_name,
                md.description,
                md.owner_user_id,
                u.name AS owner_name,
                u.email AS owner_email,
                md.created_at
            FROM managed_databases md
            LEFT JOIN users u
                ON md.owner_user_id = u.id
            ORDER BY md.id DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_database_owners():
    """Fetch active users who can own managed databases."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                id,
                name,
                email
            FROM users
            WHERE status = 'ACTIVE'
            ORDER BY name
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def create_managed_database(database_name, description, owner_user_id):
    """Register a new managed database."""

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO managed_databases
                (database_name, description, owner_user_id)
            VALUES (%s, %s, %s)
        """, (database_name, description, owner_user_id))

        connection.commit()
        return True, "Database registered successfully."

    except Error as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()


def update_managed_database(
    database_id,
    database_name,
    description,
    owner_user_id
):
    """Update an existing managed database."""

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE managed_databases
            SET
                database_name = %s,
                description = %s,
                owner_user_id = %s
            WHERE id = %s
        """, (
            database_name,
            description,
            owner_user_id,
            database_id
        ))

        connection.commit()

        if cursor.rowcount == 0:
            return True, "No changes were made."

        return True, "Database updated successfully."

    except Error as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()


# ==========================================
# ACCESS REQUEST MANAGEMENT
# ==========================================

def get_request_users():
    """Fetch active employees for access requests."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, name, email
            FROM users
            WHERE status = 'ACTIVE'
            ORDER BY name
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_request_databases():
    """Fetch available managed databases."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, database_name
            FROM managed_databases
            ORDER BY database_name
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_all_access_requests():
    """Fetch access requests with employee and database details."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                ar.id,
                ar.user_id,
                u.name AS user_name,
                u.email,
                ar.database_id,
                md.database_name,
                ar.permission_type,
                ar.justification,
                ar.status,
                ar.reviewed_by,
                a.username AS reviewer_name,
                ar.reviewed_at,
                ar.rejection_reason,
                ar.created_at
            FROM access_requests ar
            JOIN users u
                ON ar.user_id = u.id
            JOIN managed_databases md
                ON ar.database_id = md.id
            LEFT JOIN admins a
                ON ar.reviewed_by = a.id
            ORDER BY ar.created_at DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def create_access_request(
    user_id,
    database_id,
    permission_type,
    justification
):
    """Create a new database access request."""

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO access_requests (
                user_id,
                database_id,
                permission_type,
                justification
            )
            VALUES (%s, %s, %s, %s)
        """, (
            user_id,
            database_id,
            permission_type,
            justification
        ))

        connection.commit()
        return True, "Access request submitted successfully."

    except Error as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()
