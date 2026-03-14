from fastapi import Body, FastAPI
# Create FastAPI application instance
app = FastAPI() # this allows Uvicorn to identify the app and run it


BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]
# This endpoint returns all books available in the list
@app.get("/books")
async def read_all_books():
    return BOOKS

# Path parameter is used to get a specific book by title
# Example: /books/Title%20One
@app.get("/books/{book_title}")
async def read_all_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    

# Query parameter is used here
# Example: /books/?category=math
@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

# Query parameter version
# Example: /books/byauthor/?author=Author%20Two    
@app.get("/books/byauthor/")
async def read_books_by_author_path(author: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)

    return books_to_return    

# Uses both path parameter (author) and query parameter (category)
# Example: /books/Author%20Two/?category=math
@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

# -------------------- CREATE A NEW BOOK --------------------
# POST request to add a new book to the list
# Body() means data will come from request body (JSON)
# Example JSON:
# {
#   "title": "Title Seven",
#   "author": "Author Six",
#   "category": "science"
# }
@app.post("/books/create_book")
async def create_book(new_book= Body()):
    BOOKS.append(new_book)

# -------------------- UPDATE A BOOK --------------------
# PUT request to update an existing book
# The book is identified using the title
@app.put("/books/update_book")
async def update_book(updated_book= Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book

# -------------------- DELETE A BOOK --------------------
# Delete a book using its title
# Example: /books/delete_book/Title%20One
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break


'''
Get all books from a specific author using path or query parameters'''
# -------------------- GET BOOKS BY AUTHOR (PATH PARAM) --------------------
# Path parameter version
# Example: /books/byauthor/Author%20Two
@app.get("/books/byauthor/{author}")
async def read_books_by_author_path(author: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)

    return books_to_return



"""
FastAPI CRUD Pipeline

API Pipeline Flow

Client (Browser / Postman / Frontend)
            │
            ▼
        HTTP Request
            │
            ▼
        FastAPI Router
 (@app.get / @app.post / @app.put / @app.delete)
            │
            ▼
        Endpoint Function
(read_all_books, create_book, update_book, etc.)
            │
            ▼
        Business Logic
(loop through BOOKS list / modify data)
            │
            ▼
        Data Source
(BOOKS list - temporary database)
            │
            ▼
        Response Returned
            │
            ▼
Client receives JSON response
"""