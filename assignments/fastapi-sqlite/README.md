# 📘 Assignment: Persisting FastAPI Data with SQLite

## 🎯 Objective

Extend a FastAPI books API to store its data in a SQLite database instead of keeping it only in memory. Practice creating a table, using parameterized SQL queries, and preserving data between server restarts.

## 📝 Tasks

### 🛠️ Initialize the SQLite Database

#### Description
Use the provided `main.py` starter code to create a `books` table and initialize it with one sample book when the table is empty. SQLite is included with Python, so no additional database package is needed. If FastAPI and Uvicorn are not already installed, run `python -m pip install fastapi uvicorn`.

#### Requirements
Completed program should:

- Create a `books` table with an integer primary key and required `title` and `author` text columns
- Create the table only when it does not already exist
- Add the sample book only when the table is empty
- Store the database in a `books.db` file beside `main.py`


### 🛠️ Read Books from the Database

#### Description
Replace the in-memory data access in the existing GET endpoints with SQL queries that retrieve books from SQLite.

#### Requirements
Completed program should:

- Make `GET /books` return every book from the database
- Make `GET /books/{book_id}` return the matching book
- Return HTTP 404 when the requested book ID does not exist
- Convert database rows to the provided `Book` response model


### 🛠️ Persist Book Changes

#### Description
Update the POST, PUT, and DELETE endpoints to make changes in SQLite. Use SQL parameters rather than formatting user input into query strings.

#### Requirements
Completed program should:

- Make `POST /books` insert a book and return it with its generated ID and HTTP 201 status
- Make `PUT /books/{book_id}` update an existing book or return HTTP 404
- Make `DELETE /books/{book_id}` delete an existing book or return HTTP 404
- Confirm that created and updated books remain available after restarting the API
- Run the API with `python -m uvicorn main:app --reload` and verify the endpoints at `/docs`
