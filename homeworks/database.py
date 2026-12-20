"""Домашняя работа №7"""

import sqlite3

def create_connection():
    connection = sqlite3.connect("library.db")
    return connection

def create_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            author TEXT,
            publication_year INTEGER,
            genre TEXT,
            number_of_pages INTEGER,
            number_of_copies INTEGER
        )
    """)
    connection.commit()


def insert_books(connection):
    connection.execute("""
        INSERT INTO books (
            name, author, publication_year,
            genre, number_of_pages, number_of_copies
        )
        VALUES
            ('Преступление и наказание', 'Фёдор Достоевский', 1866, 'Роман', 671, 5),
            ('Война и мир', 'Лев Толстой', 1869, 'Роман', 1225, 3),
            ('Мастер и Маргарита', 'Михаил Булгаков', 1967, 'Фантастика', 480, 4),
            ('Евгений Онегин', 'Александр Пушкин', 1833, 'Роман в стихах', 224, 6),
            ('Герой нашего времени', 'Михаил Лермонтов', 1840, 'Роман', 192, 3),
            ('Отцы и дети', 'Иван Тургенев', 1862, 'Роман', 288, 4),
            ('Мёртвые души', 'Николай Гоголь', 1842, 'Поэма', 352, 2),
            ('Идиот', 'Фёдор Достоевский', 1869, 'Роман', 640, 3),
            ('Анна Каренина', 'Лев Толстой', 1877, 'Роман', 864, 5),
            ('Дубровский', 'Александр Пушкин', 1841, 'Роман', 192, 7)
    """)
    connection.commit()

def get_books(connection):
    cursor = connection.execute("SELECT * FROM books")

    books = cursor.fetchall()

    for book in books:
        print(book)


def get_books_by_author(connection, author):
    cursor = connection.execute(
        "SELECT * FROM books WHERE author = ?",
        (author,)
    )

    books = cursor.fetchall()

    for book in books:
        print(book)

def delete_book_by_id(connection, book_id):
    connection.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )
    connection.commit()

if __name__ == "__main__":

    connection = create_connection()

    create_table(connection)

    insert_books(connection)

    print("\n========== ВСЕ КНИГИ ==========")
    get_books(connection)

    print("\n========== КНИГИ ДОСТОЕВСКОГО ==========")
    get_books_by_author(connection, "Фёдор Достоевский")

    print("\n========== УДАЛЕНИЕ КНИГИ ==========")
    delete_book_by_id(connection, 1)

    print("\n========== КНИГИ ПОСЛЕ УДАЛЕНИЯ ==========")
    get_books(connection)

    connection.close()
