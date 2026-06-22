from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session, relationship
from sqlalchemy import func

engine = create_engine('sqlite:///library.db', echo=True)
print(engine)
Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    birth_year = Column (Integer, nullable=False)
    books = relationship('Book', back_populates='author')
class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    year = Column (Integer, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'))
    author = relationship('Author', back_populates='books')
Base.metadata.create_all(engine)

session = Session(engine)
author1 = Author(name='Лев Толстой', birth_year=1828)
author2 = Author(name='Федор Достоевский', birth_year=1821)
author3 = Author(name='Антон Чехов', birth_year=1860)
book1 = Book(title='Война и мир', year=1869, author=author1)
book2 = Book(title='Анна Каренина', year=1877, author=author1)
book3 = Book(title='Преступление и наказание', year=1866, author=author2)
book4 = Book(title='Идиот', year=1869, author=author2)
book5 = Book(title='Вишневый сад', year=1904, author=author3)
session.add_all([author1, author2, author3, book1, book2, book3, book4, book5])
session.commit()
session.close()

session = Session(engine)
authors = session.query(Author).all()
for author in authors:
    print(f"  {author.name}")
session.close()

session = Session(engine)
author_to_update = session.query(Author).filter_by(name='Лев Толстой').first()
if author_to_update:
    old_name = author_to_update.name
    author_to_update.name = 'Лев Николаевич Толстой'
    session.commit()
    print(f"  Имя изменено: '{old_name}' -> '{author_to_update.name}'")
else:
    print("  Автор не найден")
session.close()

session = Session(engine)
book_to_delete = session.query(Book).filter_by(title='Вишневый сад').first()
if book_to_delete:
    print(f"  Удалена книга: '{book_to_delete.title}'")
    session.delete(book_to_delete)
    session.commit()
else:
    print("  Книга не найдена")
session.close()

session = Session(engine)
books_sorted = session.query(Book).order_by(Book.year.desc()).all()
for book in books_sorted:
    print(f"  {book.title} ({book.year})")
session.close()

session = Session(engine)
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
if books_after_1950:
    for book in books_after_1950:
        print(f"  {book.title} ({book.year})")
else:
    print("  Книг после 1950 года нет")
session.close()

session = Session(engine)
author_found = session.query(Author).filter(Author.name == 'Федор Достоевский').first()
if author_found:
    print(f"  Найден автор: {author_found.name} (родился в {author_found.birth_year} году)")
    print(f"  Книги автора:")
    for book in author_found.books:
        print(f"    - {book.title} ({book.year})")
else:
    print("  Автор не найден")
session.close()

session = Session(engine)
book_count = session.query(func.count(Book.id)).scalar()
print(f"  Всего книг в библиотеке: {book_count}")
session.close()

session = Session(engine)
first_three_books = session.query(Book).order_by(Book.title).limit(3).all()
for book in first_three_books:
    print(f"  {book.title} ({book.year})")
session.close()

