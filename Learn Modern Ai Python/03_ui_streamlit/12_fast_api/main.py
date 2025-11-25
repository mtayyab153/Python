from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Book(BaseModel):
    id: int
    name: str
    author: str


book_list: List[Book] = []

@app.get("/")
def read_root():
    return {"message": "Hello! Welcome to the Book API."}

@app.get("/books", response_model=List[Book])
def get_books():
    return book_list

@app.post("/book", response_model=Book)
def add_book(book: Book):
    if any(b.id == book.id for b in book_list):
        raise HTTPException(status_code=400, detail=f"Book with id {book.id} already exists.")
    book_list.append(book)
    return book

@app.put("/book/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    if updated_book.id != book_id:
        raise HTTPException(
            status_code=400,
            detail=f"ID in body ({updated_book.id}) does not match ID in path ({book_id})."
        )

    for idx, current_book in enumerate(book_list):
        if current_book.id == book_id:
            book_list[idx] = updated_book
            return updated_book

    raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")

@app.delete("/book/{book_id}", response_model=dict)
def delete_book(book_id: int):
    for idx, current_book in enumerate(book_list):
        if current_book.id == book_id:
            book_list.pop(idx)
            return {"message": f"Book with id {book_id} has been deleted."}
    raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found.")