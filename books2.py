from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

    def __init__(
        self,
        id: int,
        title: str,
        author: str,
        description: str,
        rating: int,
        published_date: int,
    ):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date


class BookRequest(BaseModel):
    id: int | None = Field(description="ID is not needed on create", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1999, lt=2025)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "codingwithroby",
                "description": "A new description of a book",
                "rating": 5,
                "published_date": 2024,
            }
        }
    }


BOOKS = [
    Book(
        1,
        "Computer Science Pro",
        "codingwithroby",
        "A Very nice book!",
        5,
        published_date=2020,
    ),
    Book(
        2,
        "Be Fast with FastAPI",
        "codingwithroby",
        "This is a great book",
        5,
        published_date=2021,
    ),
    Book(3, "Master Endpoints", "John Doe", "Awesome Book", 5, published_date=2022),
    Book(4, "HP1", "Author 1", "Book Description", 2, published_date=2023),
    Book(5, "HP2", "Author 2", "Book Description", 3, published_date=2024),
    Book(6, "HP3", "Author 3", "Book Description", 1, published_date=2024),
]


@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/{id}")
async def read_book(id: int = Path(gt=0)):
    for b in BOOKS:
        if b.id == id:
            return b


@app.get("/books/published/")
async def read_book_by_year(year: int = Query(gt=199, lt=2025)):
    books_to_return = []
    for b in BOOKS:
        if b.published_date == year:
            books_to_return.append(b)
    return books_to_return


@app.get("/books/")
async def read_book_by_rating(rating: int = Query(gt=0, lt=6)):
    books_to_return = []
    for book in BOOKS:
        if book.rating == rating:
            books_to_return.append(book)
    return books_to_return


@app.post("/books/create")
async def create_book(book: BookRequest):
    new_book = Book(**book.model_dump())
    BOOKS.append(find_book_id(new_book))


def find_book_id(book: Book):
    book.id = BOOKS[-1].id + 1 if len(BOOKS) > 0 else 1
    return book


@app.put("/books/update")
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = Book(**book.model_dump())


@app.delete("/books/delete/{id}")
async def delete_book(id: int = Path(gt=0)):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == id:
            BOOKS.pop(i)
            break
