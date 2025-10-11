# Use the pluralsight database
USE pluralsight;


# Create the table with the fields
CREATE TABLE customers (
    id INT PRIMARY KEY,                           -- Unique identifier for each customer
    first_name VARCHAR(50) NOT NULL,              -- Customer's first name
    last_name VARCHAR(50) NOT NULL,               -- Customer's last name
    email VARCHAR(100) UNIQUE NOT NULL,           -- Customer's email address
    phone_number VARCHAR(20),                     -- Customer's phone number
    subscription_start_date DATE NOT NULL,        -- Date when the subscription started
    subscription_end_date DATE,                   -- Date when the subscription ends
    subscription_type VARCHAR(7) NOT NULL,        -- Type of subscription
    last_login TIMESTAMP                         -- Timestamp of the last login
);

# Import data into table
INSERT INTO customers (id, first_name, last_name, email, phone_number, subscription_start_date, subscription_end_date, subscription_type, last_login)
VALUES 
(001, 'Alice', 'Johnson', 'alice.johnson@example.com', '555-456-7890', '2023-01-15', '2024-01-15', 'Pro', '2023-09-10 08:15:00'),
(002, 'Bob', 'Smith', 'bob.smith@example.com', '555-654-3210', '2022-12-01', '2023-12-01', 'Basic', '2023-09-11 10:30:00'),
(003, 'Charlie', 'Brown', 'charlie.brown@example.com', NULL, '2023-03-20', '2024-03-20', 'Premium', '2023-09-12 14:22:00'),
(004, 'Diana', 'Prince', 'diana.prince@example.com', '555-123-4567', '2023-05-18', '2024-05-18', 'Pro', '2023-09-10 18:45:00'),
(005, 'Ethan', 'Hunt', 'ethan.hunt@example.com', '555-555-6666', '2023-07-25', '2024-07-25', 'Basic', '2023-09-14 09:50:00'),
(006, 'Fiona', 'Shaw', 'fiona.shaw@example.com', '555-222-1111', '2023-02-10', '2024-02-10', 'Premium', '2023-09-13 11:05:00'),
(007, 'George', 'Miller', 'george.miller@example.com', '555-222-3333', '2023-06-15', '2024-06-15', 'Pro', '2023-09-15 16:00:00'),
(008, 'Hannah', 'Montana', 'hannah.montana@example.com', NULL, '2023-04-12', '2024-04-12', 'Premium', '2023-09-16 20:30:00'),
(009, 'Igor', 'Stravinsky', 'igor.stravinsky@example.com', '555-888-9999', '2023-08-01', '2024-08-01', 'Basic', '2023-09-18 07:45:00'),
(010, 'Julia', 'Roberts', 'julia.roberts@example.com', '555-333-4444', '2023-09-10', NULL, 'Pro', '2023-09-19 12:15:00');


# Selecting data from tables
SELECT * FROM customers
WHERE id > 003;


# Select all items from table
SELECT * FROM customers;


# Change data
UPDATE customers
SET email = 'new.email@example.com'
WHERE email = 'alice.johnson@example.com';

UPDATE customers
SET email = 'alice.johnson@example.com'
WHERE email = 'new.email@example.com';