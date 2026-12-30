from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
import sqlite3

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI(title="Books API")
DATABASE_PATH = Path(__file__).with_name("books.db")


class BookCreate(BaseModel):
    title: str
    author: str


class Book(BookCreate):
    id: int


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database() -> None:
    with get_connection() as connection:
        # TODO: Create the books table if it does not exist.
        # TODO: Insert the sample book if the table is empty.
        pass


initialize_database()


@app.get("/books", response_model=list[Book])
def list_books() -> list[Book]:
    # TODO: Select all books from SQLite and convert each row to a Book.
    return []


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int) -> Book:
    # TODO: Select the book by ID. Raise HTTPException with status 404 if missing.
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book_data: BookCreate) -> Book:
    # TODO: Insert the book using SQL parameters and return the saved book.
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_data: BookCreate) -> Book:
    # TODO: Update the book by ID. Raise HTTPException with status 404 if missing.
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int) -> Response:
    # TODO: Delete the book by ID. Raise HTTPException with status 404 if missing.
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")
