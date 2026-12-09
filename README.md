# Customer Registry CLI

## 1. Project Overview

A simple command-line application built with Python to manage customer records.

The application allows users to add, view, search, update, and delete customers.

## 2. Customer Data

Each customer will have the following information:

- Customer ID: A unique identifier.
- Name: The customer's full name.
- Phone: The customer's phone number.
- Email: The customer's email address.

## 3. Functional Requirements

1. Add a new customer.
2. Display all registered customers.
3. Search for a customer using their ID.
4. Update existing customer information.
5. Delete a customer.
6. Exit the application.

## 4. Assumptions

- Each customer has a unique ID.
- Customer data will be stored temporarily in memory.
- Data will not persist after the application closes.
- The application will run through the command line.

## 5. Business Rules

- Customer IDs must be unique.
- A customer's name cannot be empty.
- A customer must exist before updating or deleting their information.
- Invalid user input should be handled without crashing the application.

## 6. Technical Requirements

- Programming Language: Python
- Interface: Command Line Interface (CLI)
- Storage: In-memory data structure
- No external frameworks or databases.
