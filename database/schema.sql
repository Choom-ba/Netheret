-- Netheret ServiceHub database. Run this file first, then seed.sql

CREATE DATABASE IF NOT EXISTS servicehub;
USE servicehub;

-- Companies that pay for IT support
CREATE TABLE customers (
    customer_id   INT AUTO_INCREMENT PRIMARY KEY,
    company_name  VARCHAR(100) NOT NULL,
    contact_email VARCHAR(254) NOT NULL,
    contact_phone VARCHAR(20)  NOT NULL,
    billing_email VARCHAR(254),
    site_address  VARCHAR(255) NOT NULL,
    support_plan  VARCHAR(20)  NOT NULL
);

-- Everyone who can log in. Only customers have a customer_id.
-- Roles: customer, tier1, tier2, tier3, manager, admin
CREATE TABLE users (
    user_id       INT AUTO_INCREMENT PRIMARY KEY,
    customer_id   INT,
    full_name     VARCHAR(100) NOT NULL,
    email         VARCHAR(254) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role          VARCHAR(10)  NOT NULL,
    failed_logins TINYINT NOT NULL DEFAULT 0,
    locked_until  DATETIME,
    high_contrast BOOLEAN NOT NULL DEFAULT FALSE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Problems reported by customers. assigned_to is empty until someone takes the ticket
CREATE TABLE tickets (
    ticket_id         INT AUTO_INCREMENT PRIMARY KEY,
    ticket_ref        VARCHAR(9)  NOT NULL UNIQUE,
    customer_id       INT NOT NULL,
    assigned_to       INT,
    related_ticket_id INT,
    title             VARCHAR(80) NOT NULL,
    description       TEXT        NOT NULL,
    category          VARCHAR(20) NOT NULL,
    priority          VARCHAR(6)  NOT NULL,
    status            VARCHAR(20) NOT NULL DEFAULT 'New',
    tier              TINYINT     NOT NULL DEFAULT 1,
    sla_due_at        DATETIME,
    created_at        DATETIME    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    resolved_at       DATETIME,
    FOREIGN KEY (customer_id)       REFERENCES customers(customer_id),
    FOREIGN KEY (assigned_to)       REFERENCES users(user_id),
    FOREIGN KEY (related_ticket_id) REFERENCES tickets(ticket_id)
);

-- The history of each ticket. is_internal marks notes meant only for staff
CREATE TABLE ticket_updates (
    update_id   INT AUTO_INCREMENT PRIMARY KEY,
    ticket_id   INT NOT NULL,
    user_id     INT NOT NULL,
    message     TEXT NOT NULL,
    is_internal BOOLEAN NOT NULL DEFAULT FALSE,
    created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ticket_id) REFERENCES tickets(ticket_id),
    FOREIGN KEY (user_id)   REFERENCES users(user_id)
);

-- Knowledge base guides. Each line of steps is one step of the guide
CREATE TABLE kb_articles (
    article_id INT AUTO_INCREMENT PRIMARY KEY,
    author_id  INT NOT NULL,
    title      VARCHAR(120) NOT NULL,
    category   VARCHAR(20)  NOT NULL,
    steps      TEXT NOT NULL,
    approved   BOOLEAN NOT NULL DEFAULT FALSE,
    FOREIGN KEY (author_id) REFERENCES users(user_id)
);

-- Engineer visits. The job sheet columns stay empty until the visit is finished
CREATE TABLE jobs (
    job_id         INT AUTO_INCREMENT PRIMARY KEY,
    ticket_id      INT NOT NULL,
    engineer_id    INT NOT NULL,
    start_time     DATETIME NOT NULL,
    end_time       DATETIME NOT NULL,
    task           VARCHAR(255) NOT NULL,
    bring          VARCHAR(255),
    work_done      TEXT,
    minutes_spent  SMALLINT,
    parts_used     VARCHAR(255),
    signature_file VARCHAR(255),
    completed      BOOLEAN NOT NULL DEFAULT FALSE,
    FOREIGN KEY (ticket_id)   REFERENCES tickets(ticket_id),
    FOREIGN KEY (engineer_id) REFERENCES users(user_id)
);

-- Security log: every time someone is refused a page
CREATE TABLE access_log (
    log_id     INT AUTO_INCREMENT PRIMARY KEY,
    user_id    INT NOT NULL,
    path       VARCHAR(255) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);