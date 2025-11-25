from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import mysql.connector

app = FastAPI()

# Pydantic models
class BookIn(BaseModel):
    name: str
    author: str

class BookOut(BookIn):
    id: int

# Database connection function
def get_connection():
    return mysql.connector.connect(
        host="xxxx",
        user="xxxxx",
        password="",  # 🔁 Update with your password
        database="books_db"
    )

@app.get("/")
def read_root():
    return {"message": "Hello! Welcome to the Book API."}

@app.get("/books", response_model=List[BookOut])
def get_books():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.post("/book", response_model=BookOut)
def add_book(book: BookIn):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (name, author) VALUES (%s, %s)",
        (book.name, book.author)
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return BookOut(id=new_id, name=book.name, author=book.author)

@app.put("/book/{book_id}", response_model=BookOut)
def update_book(book_id: int, updated_book: BookIn):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM books WHERE id = %s", (book_id,))
    if not cursor.fetchone():
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")

    cursor.execute(
        "UPDATE books SET name = %s, author = %s WHERE id = %s",
        (updated_book.name, updated_book.author, book_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return BookOut(id=book_id, name=updated_book.name, author=updated_book.author)

@app.delete("/book/{book_id}", response_model=dict)
def delete_book(book_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM books WHERE id = %s", (book_id,))
    if not cursor.fetchone():
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")

    cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": f"Book with id {book_id} has been deleted."}
