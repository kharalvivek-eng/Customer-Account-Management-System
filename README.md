# Customer & Account Management System

A console-based application built with **Python and SQLite** to manage customers, create accounts, update customer information, and generate account reports.

## Features

- **Add Customers:** Register customers with their names and ages.
- **Create Accounts:** Create multiple accounts linked to an existing customer.
- **View Customers:** Retrieve customer records using different SQL queries.
- **Update Customers:** Modify existing customer information.
- **Delete Customers:** Delete customers and their related accounts.
- **Account Reports:** Generate account statistics for each customer.

## Technologies Used

- Python
- SQLite
- SQL

## SQL Concepts Practiced

- CREATE TABLE
- INSERT, SELECT, UPDATE, DELETE
- WHERE, AND, OR
- ORDER BY, LIMIT
- Primary Keys and Foreign Keys
- LEFT JOIN
- GROUP BY
- COUNT, SUM, MAX, MIN, AVG
- COALESCE
- Parameterized Queries

## Python Concepts Practiced

- Functions
- Loops and Conditional Statements
- Lists and Tuples
- Exception Handling
- Input Validation
- Database Connections
- Cursor Operations
- Fetching and Committing Database Changes

## Database Structure

The application uses two related tables:

**1. Customers**
- `customer_id` – Unique customer identifier
- `name` – Customer name
- `age` – Customer age

**2. Accounts**
- `account_id` – Unique account identifier
- `customer_id` – ID linking the account to its customer
- `balance` – Account balance

The relationship between these tables is established using a foreign key.

## How to Run

1. Make sure Python is installed.
2. Clone or download this repository.
3. Open the project folder in your terminal.
4. Run:

```bash
python main.py
```

The SQLite database file (`sys.db`) is automatically created when the application connects to it for the first time.

## What I Learned

Through this project, I practiced connecting Python with SQLite and working with relational databases.

I developed a better understanding of CRUD operations, primary and foreign keys, SQL queries, JOINs, aggregate functions, database relationships, and how Python interacts with stored data.

I also practiced handling user input and organizing database operations into functions.

## AI Assistance

I used AI assistance to understand unfamiliar concepts, troubleshoot errors, and improve code documentation while developing this project.

---

**Developed by Vivek**
:::
