import os
import sqlite3

# DATABASE LOCATION SETUP
# __file__ represents the location of this Python file.
# abspath() converts it into an absolute path.
# dirname() extracts the folder containing this file.
# chdir() makes that folder the current working directory.
# WHY: This ensures that sys.db is created or accessed in the project folder,
# even when the program is launched from a different directory.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# DATABASE CONNECTION
# connect() establishes a connection between Python and the SQLite database.
# If sys.db does not exist, SQLite automatically creates the database file.
# The connection object is used to execute database operations and save changes.
connection = sqlite3.connect("sys.db")

# FOREIGN KEY ENFORCEMENT
# SQLite does not enforce foreign key constraints by default.
# This command enables foreign key checking for this connection.
# WHY: It prevents account records from referencing customers that do not exist.
connection.execute("PRAGMA foreign_keys = ON")

# CURSOR CREATION
# A cursor is an object used to execute SQL statements.
# It also allows Python to retrieve the results returned by SQL queries.
# Think of it as the communication interface between Python and SQLite.
cursor = connection.cursor()

# CUSTOMERS TABLE
# CREATE TABLE IF NOT EXISTS creates the table only when it does not already exist.
# customer_id: Unique identifier automatically generated for each customer.
# PRIMARY KEY: Ensures that every customer has a unique ID.
# AUTOINCREMENT: Automatically generates the next available ID.
# NOT NULL: Prevents a customer record from having an empty name.
# age: Stores the customer's age as an integer.
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
               customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               age INTEGER
)""")

# ACCOUNTS TABLE
# This table stores the accounts belonging to customers.
# account_id: Unique identifier for each account.
# customer_id: Connects an account to its owner in the customers table.
# balance: Stores the account balance as a numeric value.
# FOREIGN KEY: Establishes a relationship between the two tables.
# REFERENCES: Identifies the parent table and column being referenced.
# WHY: This database relationship helps maintain consistent customer-account data.
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts(
               account_id INTEGER PRIMARY KEY AUTOINCREMENT,
               customer_id INTEGER,
               balance REAL,
               FOREIGN KEY (customer_id)
               REFERENCES customers(customer_id)
)""")

# MAIN PROGRAM
# This is the central function responsible for controlling the application.
# It displays the menu, receives user input, and directs execution
# to the appropriate function depending on the selected option.
def main():

    # INFINITE MENU LOOP
    # while True repeatedly displays the menu until the user chooses to exit.
    # break is used later to terminate this loop.
    while True:
        print('''
    1. Add customer
    2. Create account
    3. View all customers in evey features
    4. Update (customer)
    5. Delete (customer)
    6. View All
    7. Exit         ''')

        # USER INPUT AND TYPE CONVERSION
        # input() receives the user's selection as a string.
        # int() converts that string into an integer for comparison.
        # try/except handles invalid input that causes a ValueError.
        try:
           choice = int(input("Choose (1,2 etc..): "))
        except ValueError:
            print("Enter number INTEGER!")
            choice = int(input("Choose (1,2 etc..): "))

        # OPTION 1: ADD CUSTOMER
        # Collects the customer's name and age before inserting the record.
        if choice == 1:
            name = input("Name: ")

            # INPUT VALIDATION
            # int() ensures that the age is entered as an integer.
            # A ValueError occurs if the input cannot be converted.
            try:
               age = int(input("Age: "))

               # BUSINESS RULE VALIDATION
               # An age below zero is not accepted by this application.
               if age < 0:
                   print("Age cannot be negative!")
                   continue

            except ValueError:
               print("INVALID Enter INTEGER!")
               continue

            # FUNCTION CALL
            # Sends the collected information to get_customer().
            # The function inserts the record and returns its generated ID.
            customer_id = get_customer(name, age)

        # OPTION 2: CREATE ACCOUNT
        # Allows the user to create one or more accounts for an existing customer.
        elif choice == 2:

            # RETRIEVE EXISTING CUSTOMERS
            # SELECT retrieves the customer ID and name from the database.
            # These records are needed to identify the account owner.
            cursor.execute("""
            SELECT customer_id, name
            FROM customers
            """)

            # FETCH QUERY RESULTS
            # fetchall() retrieves every returned row.
            # The result is stored as a list of tuples.
            # Each tuple contains the selected customer ID and name.
            customers = cursor.fetchall()

            # DISPLAY AVAILABLE CUSTOMERS
            # The loop goes through each customer record.
            # customer[0] represents the ID.
            # customer[1] represents the name.
            for customer in customers:
                print(f"ID: {customer[0]} | Name: {customer[1]}")

            # CHECK WHETHER CUSTOMERS EXIST
            # An empty list evaluates to False.
            # Account creation cannot continue without an existing customer.
            if not customers:
                print("No customer found!")
                continue  # Skip the rest of this menu iteration and return to the menu.

            # GET CUSTOMER ID
            # The user chooses which existing customer will own the new account.
            # int() converts the entered ID into an integer.
            try:
               customer_id = int(input("Customer ID: "))

            except ValueError:
                print("Only INTEGER!")
                continue

            # VALIDATE CUSTOMER ID
            # found is a Boolean flag used to track whether a matching ID exists.
            # It starts as False because no matching customer has been checked yet.
            found = False

            # Search through the retrieved customer records.
            for customer in customers:

               # Compare the entered ID with the ID in the current customer record.
               if customer_id == customer[0]:

                 # A matching customer has been found.
                 found = True

                 # Stop searching because the required customer has been found.
                 break

            # DECISION BASED ON THE SEARCH RESULT
            if found:
                print("Valid!")
            else:
                print("Try again")
                continue

            # ACCOUNT QUANTITY VALIDATION
            # Keep requesting input until the user enters a positive integer.
            # The loop prevents invalid quantities from reaching the creation process.
            while True:
               try:
                 cho = int(input("How many accounts do you want: "))

                 # Account quantity must be greater than zero.
                 if cho <=0:
                     print("Enter a number greater than 0!")
                     continue

                 # A valid quantity has been entered, so exit this validation loop.
                 break

               except ValueError:
                   print("INVALID INPUT!")

            # ACCOUNT CREATION LOOP
            # range(cho) repeats the account creation process cho times.
            # i starts at 0, so i + 1 displays account numbers starting from 1.
            for i in range (cho):

                # BALANCE VALIDATION LOOP
                # Keep requesting a balance until a valid positive number is entered.
                while True:

                  try:
                     # float() allows the balance to contain decimal values.
                     balance = float(input(f"Balance for account {i+1}: "))

                     # Reject zero and negative balances.
                     if balance <=0:
                         print("Enter a number greater than 0!")
                         continue

                     # DATABASE INSERTION
                     # Send the selected customer ID and balance to get_id_bal().
                     # This function inserts the account into the accounts table.
                     get_id_bal(customer_id, balance)

                     # Exit the balance loop after successful insertion.
                     break

                  except ValueError:
                      print("ONLY NUMBERS!")
                      continue

        # OPTION 3: VIEW CUSTOMERS USING DIFFERENT SQL FEATURES
        elif choice == 3:

           # Calls the function that demonstrates filtering, sorting, and LIMIT.
           view_all_cu()

        # OPTION 4: UPDATE CUSTOMER
        # Allows the user to change an existing customer's name.
        elif choice == 4:

           # Retrieve customer IDs and names so the user can see available records.
           cursor.execute("""
            SELECT customer_id, name
            FROM customers
            """)

           # Store all returned customer records.
           customers = cursor.fetchall()

           # Prevent an update attempt when no customers exist.
           if not customers:
                print("No customers found!")
                continue

           # Display the available customer records.
           for customer in customers:
                print(f"ID: {customer[0]} | Name: {customer[1]}")

           # Collect the replacement name and the ID of the customer to update.
           name1 = input("New name: ")
           try:
               ids = int(input("Which id: "))
           except ValueError:
              print("Only INTEGER!")
              ids = int(input("Which id: "))

           # Pass the new name and selected ID to the update function.
           update(name1,ids)

        # OPTION 5: DELETE CUSTOMER
        # Removes a customer and the accounts associated with that customer.
        elif choice == 5:

            # Retrieve customer IDs and names before asking which customer to delete.
            cursor.execute("""
            SELECT customer_id, name
            FROM customers
            """)

            # Store the query results in a list of tuples.
            customers = cursor.fetchall()

            # There is nothing to delete if the customers table is empty.
            if not customers:
                print("No customers found!")
                continue

            # Display the available customers.
            for customer in customers:
                print(f"ID: {customer[0]} | Name: {customer[1]}")

            # Validate the customer ID entered for deletion.
            try:
                idss = int(input("Which customer do you want to delete enter id of it: "))

                # Customer IDs must be positive numbers.
                if idss <=0:
                    print("INVALID!")
                    continue

            except ValueError:
                print("Only INTEGER!")
                continue

            # Call deletes() to remove the customer's accounts and customer record.
            deletes(idss)

        # OPTION 6: VIEW ACCOUNT REPORTS
        elif choice  == 6:

            # Generate account statistics grouped by customer.
            view_all()

        # OPTION 7: EXIT APPLICATION
        elif choice == 7:

            # break immediately terminates the main menu's while loop.
            break

# FUNCTION: INSERT A CUSTOMER
# This function receives a name and age from main().
# Its responsibility is to insert a new customer record into the database.
def get_customer(name,age):

    # INSERT INTO specifies the table and columns receiving the new data.
    # VALUES specifies the values being inserted.
    # The ? symbols are parameter placeholders.
    # WHY: Parameters separate SQL instructions from user-provided values.
    # This helps prevent SQL injection and avoids manually building SQL strings.
    cursor.execute("""
INSERT INTO customers(name,age)
VALUES (?,?)""",(name,age))

    # lastrowid returns the automatically generated ID from the latest INSERT.
    # This allows the program to identify the customer that was just created.
    customer_id = cursor.lastrowid

    # commit() saves the pending database transaction permanently.
    # Without committing, the inserted record may not be saved as expected.
    connection.commit()

    # return sends the generated customer ID back to the function's caller.
    return customer_id

# FUNCTION: CREATE AN ACCOUNT
# Receives the selected customer's ID and the account balance.
# Its responsibility is to insert a new account linked to that customer.
def get_id_bal(customer_id, balance):

    # Insert a new record into the accounts table.
    # customer_id identifies the owner of the account.
    # balance stores the account's starting balance.
    # Parameter placeholders safely pass both values to SQLite.
    cursor.execute("""
INSERT INTO accounts(customer_id, balance)
VALUES (?,?)""",(customer_id,balance))

    # Save the account insertion to the database.
    connection.commit()

# FUNCTION: VIEW CUSTOMERS WITH DIFFERENT SQL FEATURES
# This function demonstrates how SQL can retrieve and organize customer records.
# It uses WHERE, AND, OR, ORDER BY, and LIMIT.
def view_all_cu():

   # WHERE filters records based on a condition.
   # This query returns customers whose age is below 18.
   cursor.execute("""
SELECT * FROM customers
WHERE age < 18
""")

   # Fetch all records returned by the query.
   customers = cursor.fetchall()

   # Print each customer record.
   for cut in customers:
     print(cut)

   # This query returns customers whose age is above 18.
   # Notice that customers aged exactly 18 are not included.
   cursor.execute("""
SELECT * FROM customers
WHERE age > 18
""")

   customers = cursor.fetchall()

   for cut in customers:
       print(cut)

   # AND combines conditions.
   # Both conditions must be True for a record to be returned.
   # This selects customers older than 30 and younger than 40.
   cursor.execute("""
SELECT * FROM customers
WHERE age > 30 AND age < 40
""")

   customers = cursor.fetchall()

   for cut in customers:
       print(cut)

   # OR combines conditions where at least one must be True.
   # This selects customers aged exactly 25 or exactly 50.
   cursor.execute("""
SELECT * FROM customers
WHERE age = 25 OR age = 50
""")

   customers = cursor.fetchall()

   for cut in customers:
       print(cut)

   # ORDER BY sorts the returned customer records by age.
   # ASC means ascending order, from the smallest value to the largest.
   cursor.execute("""
SELECT * FROM customers
ORDER BY age ASC
""")

   customers = cursor.fetchall()

   for cut in customers:
       print(cut)

   # DESC means descending order, from the largest value to the smallest.
   cursor.execute("""
SELECT * FROM customers
ORDER BY age DESC
""")

   customers = cursor.fetchall()

   for cut in customers:
       print(cut)

   # LIMIT restricts how many records the query returns.
   # This query returns a maximum of five customer records.
   cursor.execute("""
SELECT * FROM customers
LIMIT 5
""")

   # Store the returned records in students.
   students = cursor.fetchall()

   for student in students:
    print(student)

# FUNCTION: UPDATE CUSTOMER INFORMATION
# Receives the replacement name and the ID of the customer to update.
# Its responsibility is to modify an existing customer record.
def update(name1,ids):

   # UPDATE identifies the table whose records will be modified.
   # SET specifies the column and its new value.
   # WHERE identifies the exact record that should be updated.
   # The placeholders safely pass the new name and customer ID.
   cursor.execute("""
UPDATE customers
SET name = ?
WHERE customer_id= ?
""", (name1, ids))

   # rowcount reports how many rows were affected by the latest SQL statement.
   # Here, it tells us whether a customer record matched the supplied ID.
   a = cursor.rowcount

   # If zero rows were affected, no customer with that ID was updated.
   if a == 0:
       print("Customer not found!")
   else:
       print("Customer name successfully added!")

   # Commit saves the update permanently to the database.
   connection.commit()

# FUNCTION: DELETE CUSTOMER AND RELATED ACCOUNTS
# Receives the ID of the customer selected for deletion.
# Its responsibility is to remove the customer's related accounts
# and then remove the customer record.
def deletes(idss):

    # DELETE RELATED ACCOUNTS FIRST
    # accounts is the child table because it references customers.
    # The WHERE condition selects only accounts belonging to this customer.
    # WHY: The referenced customer cannot be deleted first while related
    # account records still depend on that customer through the foreign key.
    cursor.execute("""
DELETE FROM accounts
WHERE customer_id = ?
""", (idss,))

    # DELETE THE CUSTOMER RECORD
    # After removing the related accounts, delete the customer.
    # The customer_id condition ensures that only the selected customer is targeted.
    cursor.execute("""
DELETE FROM customers
WHERE customer_id = ?
""", (idss,))

    # CHECK THE RESULT OF THE CUSTOMER DELETE
    # rowcount belongs to the most recently executed DELETE statement.
    # A value of 0 means no customer record matched the supplied ID.
    if cursor.rowcount == 0:
       print("Customer not found!")
    else:
       print("Customer and related accounts deleted successfully!")

    # Commit saves both deletion operations to the database.
    connection.commit()

# FUNCTION: GENERATE ACCOUNT REPORTS
# This function combines customer and account data to produce statistics.
# It demonstrates LEFT JOIN, GROUP BY, COUNT, SUM, MAX, MIN, AVG, and COALESCE.
def view_all():

    # JOIN combines records from related database tables.
    # LEFT JOIN keeps every customer from the left table (customers),
    # including customers who do not have any accounts.
    # ON defines how the two tables are connected.
    # GROUP BY groups the account records belonging to each customer.
    cursor.execute("""
SELECT
     customers.name,

     COUNT(accounts.account_id),

     COALESCE(SUM(accounts.balance), 0),

     COALESCE(MAX(accounts.balance), 0),

     COALESCE(MIN(accounts.balance), 0),

     COALESCE(AVG(accounts.balance), 0)
FROM customers
LEFT JOIN accounts
ON customers.customer_id = accounts.customer_id
GROUP BY customers.customer_id  """)

    # FETCH REPORT RESULTS
    # fetchall() retrieves all rows returned by the report query.
    # Each row is represented as a tuple.
    results = cursor.fetchall()

    # DISPLAY REPORT
    # Each row contains one customer's name and calculated account statistics.
    for row in results :
        print(f"name: {row[0]}")
        print(f"Total accounts: {row[1]}")
        print(f"SUM: {row[2]}")
        print(f"MAX: {row[3]}")
        print(f"MIN: {row[4]}")
        print(f"AVG: {row[5]}")

# PROGRAM ENTRY POINT
# __name__ is a special Python variable.
# When this file is executed directly, Python sets __name__ to "__main__".
# This condition prevents main() from running automatically if this file
# is imported into another Python file as a module.
if __name__ == "__main__":
    main()

# DATABASE CONNECTION CLEANUP
# close() ends the connection between Python and the SQLite database.
# WHY: Closing the connection releases the resources associated with it.
connection.close()

# Display a message after the main program has finished.
print("Program completed!")
