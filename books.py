from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {"title": "Title One", "author": "Author One", "category": "science"},
    {"title": "Title Two", "author": "Author Two", "category": "science"},
    {"title": "Title Three", "author": "Author Three", "category": "history"},
    {"title": "Title Four", "author": "Author Four", "category": "math"},
    {"title": "Title Five", "author": "Author Five", "category": "math"},
    {"title": "Title Six", "author": "Author Two", "category": "math"},
]


@app.post("/books/create")
async def create_book(book: dict = Body()):
    BOOKS.append(book)


@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/{title}")
async def get_book_by_title(title: str):
    for b in BOOKS:
        if b["title"].casefold() == title.casefold():
            return b
    return {"error": "Book not found"}


@app.get("/books/")
async def get_books_by_category(category: str):
    books_in_category = []
    for b in BOOKS:
        if b["category"].casefold() == category.casefold():
            books_in_category.append(b)

    return books_in_category


@app.get("/books/by-author/")
async def get_books_by_author(author: str):
    books_by_author = []
    for b in BOOKS:
        if b["author"].casefold() == author.casefold():
            books_by_author.append(b)
    return books_by_author


@app.get("/books/{author}/")
async def get_books_by_author_and_category(author: str, category: str):
    books_by_author_and_category = []
    for b in BOOKS:
        if (
            b["author"].casefold() == author.casefold()
            and b["category"].casefold() == category.casefold()
        ):
            books_by_author_and_category.append(b)

    return books_by_author_and_category


@app.put("/books/update")
async def update_book(book: dict = Body()):
    for b in range(len(BOOKS)):
        if BOOKS[b]["title"].casefold() == book["title"].casefold():
            BOOKS[b] = book
            return {"message": "Book updated successfully"}


@app.delete("/books/delete/{title}")
async def delete_book(title: str):
    for b in range(len(BOOKS)):
        if BOOKS[b]["title"].casefold() == title.casefold():
            del BOOKS[b]
            return {"message": "Book deleted successfully"}
