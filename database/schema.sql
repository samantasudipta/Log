
-- ==========================================
-- DB ACCESS GOVERNANCE SYSTEM
-- Database Schema
-- ==========================================

CREATE DATABASE IF NOT EXISTS db_access_governance;

USE db_access_governance;


-- 1. ADMINS TABLE
-- Stores administrator login information

CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    status ENUM('ACTIVE', 'INACTIVE') DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;


-- 2. DEPARTMENTS TABLE
-- Stores organization departments

CREATE TABLE IF NOT EXISTS departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    status ENUM('ACTIVE', 'INACTIVE')
        NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 3. USERS TABLE
-- Stores employee information

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department_id INT,
    status ENUM('ACTIVE', 'INACTIVE') DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_users_department
        FOREIGN KEY (department_id)
        REFERENCES departments(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- 4. DATABASES TABLE
-- Stores information about managed databases

CREATE TABLE IF NOT EXISTS managed_databases (
    id INT AUTO_INCREMENT PRIMARY KEY,
    database_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    owner_user_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_databases_owner
        FOREIGN KEY (owner_user_id)
        REFERENCES users(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- 5. ACCESS REQUESTS TABLE
-- Stores employee database access requests

CREATE TABLE IF NOT EXISTS access_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    database_id INT NOT NULL,
    permission_type ENUM('READ', 'WRITE', 'ADMIN') NOT NULL,
    justification TEXT NOT NULL,
    status ENUM(
        'PENDING',
        'APPROVED',
        'REJECTED',
        'CANCELLED'
    ) DEFAULT 'PENDING',
    reviewed_by INT,
    reviewed_at DATETIME,
    rejection_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_requests_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT fk_requests_database
        FOREIGN KEY (database_id)
        REFERENCES managed_databases(id),

    CONSTRAINT fk_requests_admin
        FOREIGN KEY (reviewed_by)
        REFERENCES admins(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- 6. ACCESS GRANTS TABLE
-- Stores approved database permissions

CREATE TABLE IF NOT EXISTS access_grants (
    id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL UNIQUE,
    user_id INT NOT NULL,
    database_id INT NOT NULL,
    permission_type ENUM('READ', 'WRITE', 'ADMIN') NOT NULL,
    start_date DATETIME NOT NULL,
    expiry_date DATETIME,
    status ENUM(
        'ACTIVE',
        'REVOKED',
        'EXPIRED'
    ) DEFAULT 'ACTIVE',
    granted_by INT,
    revoked_by INT,
    revoked_at DATETIME,
    revocation_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_grants_request
        FOREIGN KEY (request_id)
        REFERENCES access_requests(id),

    CONSTRAINT fk_grants_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT fk_grants_database
        FOREIGN KEY (database_id)
        REFERENCES managed_databases(id),

    CONSTRAINT fk_grants_admin
        FOREIGN KEY (granted_by)
        REFERENCES admins(id)
        ON DELETE SET NULL,

    CONSTRAINT fk_grants_revoked_by
        FOREIGN KEY (revoked_by)
        REFERENCES admins(id)
        ON DELETE SET NULL,

    CONSTRAINT chk_grant_expiry
        CHECK (expiry_date IS NULL OR expiry_date > start_date)
) ENGINE=InnoDB;


-- 7. SECURITY RISKS TABLE
-- Stores identified security risks

CREATE TABLE IF NOT EXISTS security_risks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    severity ENUM('LOW', 'MEDIUM', 'HIGH', 'CRITICAL')
        DEFAULT 'LOW',
    status ENUM('OPEN', 'IN_PROGRESS', 'RESOLVED')
        DEFAULT 'OPEN',
    user_id INT,
    database_id INT,
    created_by INT,
    resolved_by INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at DATETIME,

    CONSTRAINT fk_risks_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE SET NULL,

    CONSTRAINT fk_risks_database
        FOREIGN KEY (database_id)
        REFERENCES managed_databases(id)
        ON DELETE SET NULL,

    CONSTRAINT fk_risks_created_by
        FOREIGN KEY (created_by)
        REFERENCES admins(id)
        ON DELETE SET NULL,

    CONSTRAINT fk_risks_resolved_by
        FOREIGN KEY (resolved_by)
        REFERENCES admins(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- 8. AUDIT LOGS TABLE
-- Records important administrative activities

CREATE TABLE IF NOT EXISTS audit_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    admin_id INT,
    action VARCHAR(100) NOT NULL,
    entity_type VARCHAR(50),
    entity_id INT,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_audit_admin
        FOREIGN KEY (admin_id)
        REFERENCES admins(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- 9. ACCESS REVIEWS TABLE
-- Stores periodic access permission reviews

CREATE TABLE IF NOT EXISTS access_reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    grant_id INT NOT NULL,
    reviewed_by INT,
    review_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    decision ENUM('KEEP', 'REVOKE') NOT NULL,
    comments TEXT,

    CONSTRAINT fk_reviews_grant
        FOREIGN KEY (grant_id)
        REFERENCES access_grants(id),

    CONSTRAINT fk_reviews_admin
        FOREIGN KEY (reviewed_by)
        REFERENCES admins(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;


-- ==========================================
-- END OF DATABASE SCHEMA
-- ==========================================
