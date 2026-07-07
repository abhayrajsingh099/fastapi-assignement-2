from fastapi import FastAPI

app = FastAPI()

books = [{"id": 1, "title": "The Guide", "author": "R K Narayan","genre": "Fiction", "language": "English", "available": True},
        {"id": 2, "title": "Wings of Fire", "author": "A P J Abdul Kalam", "genre": "Biography", "language": "English", "available": True},
        {"id": 3, "title": "Python Basics", "author": "Code Team", "genre": "Technology", "language": "English", "available": False},
        {"id": 4, "title": "Telugu Stories", "author": "Local Author", "genre": "Fiction", "language": "Telugu", "available":True}]

@app.get('/')
def home():
    return {
        "message": "Library API is running"
    }


@app.get('/books')
def get_book_by_genre(genre: str|None=None):
    data = []
    if genre:
        for book in books:
            if book['genre'] == genre:
                data.append(book)
        return data

    return data

@app.get('/books-by-language')
def get_book_by_language(language: str|None=None):
    data = []
    if language:
        for book in books:
            if book['language'] == language:
                data.append(book)

    return data

@app.get('/books')
def get_books():
    return books

@app.get('/books/{book_id}')
def get_book_by_id(book_id: int):

    for book in books:
        if book['id'] == id:
            return book

    return {
        "error":"Book not Found"
    }

