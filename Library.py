class Book:
    def __init__(self, name, author, count):
        self.name = name
        self.author = author
        self.count = count

    def __str__(self):
        return f"«{self.name}» — {self.author} (Кількість: {self.count})"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, name, author, count):
        # Шукаємо, чи є вже така книга (співпадіння назви ТА автора)
        for book in self.books:
            if book.name == name and book.author == author:
                book.count += count
                print(f"Додано {count} прим. до існуючої книги: {name}")
                return

        # Якщо не знайшли — створюємо новий об'єкт Book
        new_book = Book(name, author, count)
        self.books.append(new_book)
        print(f"Додано нову книгу: {name}")

    def user_take_book(self, name, author):
        for book in self.books:
            if book.name == name and book.author == author:
                if book.count > 0:
                    book.count -= 1
                    print(f"Ви взяли книгу: {name}")
                    return
                else:
                    print(f"Книги «{name}» зараз немає в наявності.")
                    return
        print(f"Книгу «{name}» ({author}) не знайдено в бібліотеці.")

    def show_books(self):
        print("\n--- Список книг у бібліотеці ---")
        if not self.books:
            print("Бібліотека порожня.")
        for book in self.books:
            print(book)
        print("--------------------------------\n")


# Тестування
lib = Library()
lib.add_book("Кобзар", "Тарас Шевченко", 5)
lib.add_book("1984", "Джордж Орвелл", 2)
lib.add_book("Кобзар", "Тарас Шевченко", 3)  # Додасть до кількості

lib.show_books()

lib.user_take_book("1984", "Джордж Орвелл")
lib.user_take_book("Гаррі Поттер", "Дж. Роулінг")  # Неіснуюча книга

lib.show_books()