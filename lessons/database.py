import sqlite3

if __name__ == '__main__':
    conn = sqlite3.connect('database.db')
    # для начала нужно создать таблицу
    conn.execute(""""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY, 
        name TEXT,  
        age INTEGER, 
        city TEXT
    ) 
    """)

    # добавим данные
    conn.execute(""""
    INSERT INTO students(name, age, city) VALUES
    ('Asanbek', 29, 'Bishkek')
    """)
    conn.execute(""""
    INSERT INTO students(name, age, city) VALUES
    ('Marat', 30, 'Bishkek')
    """)
    conn.commit()

    result = conn.execute(
        'SELECT * FROM students'
        ''
    )

    conn.close()

