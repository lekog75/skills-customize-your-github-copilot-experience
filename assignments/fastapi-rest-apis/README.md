# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API with FastAPI to manage a small collection of books. Practice defining endpoints, handling JSON requests, validating data with Pydantic, and returning appropriate HTTP status codes.

## 📝 Tasks

### 🛠️ Create Read Endpoints

#### Description
Use the provided `main.py` starter code to create endpoints that let a client list all books and retrieve one book by its ID. Install FastAPI and Uvicorn with `python -m pip install fastapi uvicorn`, then run the API with `python -m uvicorn main:app --reload`.

#### Requirements
Completed program should:

- Start a FastAPI application
- Implement `GET /books` to return the collection of books as JSON
- Implement `GET /books/{book_id}` to return the matching book
- Return an HTTP 404 response when the requested book ID does not exist
- Use the provided Pydantic models for book data


### 🛠️ Add Create, Update, and Delete Endpoints

#### Description
Add endpoints that allow clients to create, replace, and delete books in the in-memory collection. Use the `BookCreate` model to validate incoming JSON request bodies.

#### Requirements
Completed program should:

- Implement `POST /books` to create a book and return it with a unique ID and HTTP 201 status
- Implement `PUT /books/{book_id}` to replace an existing book
- Implement `DELETE /books/{book_id}` to remove an existing book and return HTTP 204
- Return HTTP 404 when an update or delete targets a book that does not exist
- Verify the endpoints and request validation using FastAPI's `/docs` page
